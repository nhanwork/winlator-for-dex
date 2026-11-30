#!/usr/bin/env python3
"""Repoint bundled guest assets from upstream Winlator to the independent DeX package."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

OLD = b"/data/data/com.winlator/files/rootfs"
SHORT = b"/data/data/com.winlator.dex/r"
# Keep the upstream length: patched glibc copies fixed-size path prefixes.
NEW = SHORT + b"/.././r"
OLD_WIDE = OLD.decode().encode("utf-16le")
SHORT_WIDE = SHORT.decode().encode("utf-16le")
NEW_WIDE = NEW.decode().encode("utf-16le")
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "app/app/src/main/assets"
WORK = ROOT / ".work/asset-patch"


def contains_old(data):
    return OLD in data or OLD_WIDE in data


def contains_stale(data):
    data = data.replace(NEW, b"").replace(NEW_WIDE, b"")
    return any(path in data for path in (OLD, SHORT, OLD_WIDE, SHORT_WIDE))


def patch_c_strings(data, old, new):
    start = 0
    changed = 0
    unit = 2 if old == OLD_WIDE else 1
    terminator = b"\0" * unit
    while True:
        index = data.find(old, start)
        if index < 0:
            break
        end = data.find(terminator, index + len(old))
        while end >= 0 and (end - index) % unit:
            end = data.find(terminator, end + 1)
        if end < 0:
            raise RuntimeError("unterminated guest path string")
        end += unit
        suffix = data[index + len(old):end]
        replacement = new + suffix
        if len(replacement) > end - index:
            raise RuntimeError("replacement path is longer than original")
        padding = b"\0" * (end - index - len(replacement))
        data = data[:index] + replacement + padding + data[end:]
        start = index + len(new)
        changed += 1
    return data, changed


def patch_file(path):
    if path.is_symlink():
        target = os.readlink(path)
        if OLD.decode() in target:
            os.unlink(path)
            os.symlink(target.replace(OLD.decode(), NEW.decode()), path)
            return 1
        return 0
    if not path.is_file():
        return 0
    if path.name == "ld.so.cache":
        path.unlink()
        return 1
    data = path.read_bytes()
    if not contains_old(data):
        return 0
    if b"\0" not in data:
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            pass
        else:
            path.write_bytes(text.replace(OLD.decode(), NEW.decode()).encode("utf-8"))
            return text.count(OLD.decode())
    data, count = patch_c_strings(data, OLD, NEW)
    data, wide_count = patch_c_strings(data, OLD_WIDE, NEW_WIDE)
    path.write_bytes(data)
    return count + wide_count


def patch_tree(tree):
    return sum(patch_file(path) for path in tree.rglob("*"))


def extract(archive, destination):
    subprocess.run(["tar", "--zstd", "-xf", str(archive), "-C", str(destination)], check=True)


def pack(tree, archive):
    temporary = archive.with_suffix(archive.suffix + ".tmp")
    env = os.environ.copy()
    env["ZSTD_CLEVEL"] = "19"
    subprocess.run(["tar", "--zstd", "-cf", str(temporary), "-C", str(tree), "."], check=True, env=env)
    temporary.replace(archive)


def tree_contains_old(tree):
    for path in tree.rglob("*"):
        if path.is_symlink():
            target = os.readlink(path)
            if OLD.decode() in target or SHORT.decode() in target.replace(NEW.decode(), ""):
                return True
        elif path.is_file() and contains_stale(path.read_bytes()):
            return True
    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="verify only; do not modify assets")
    args = parser.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    failures = []
    patched = 0
    for archive in sorted(ASSETS.rglob("*.tzst")):
        with tempfile.TemporaryDirectory(prefix="asset-", dir=WORK) as temporary:
            tree = Path(temporary)
            extract(archive, tree)
            count = patch_tree(tree) if not args.check else int(tree_contains_old(tree))
            if args.check:
                if count:
                    failures.append(str(archive.relative_to(ROOT)))
            elif count:
                if tree_contains_old(tree):
                    raise RuntimeError(f"stale guest path remains in {archive}")
                pack(tree, archive)
                patched += 1
                print(f"patched {archive.relative_to(ROOT)} ({count} strings)")
    if failures:
        raise SystemExit("old guest path remains in:\n" + "\n".join(failures))
    print("check passed" if args.check else f"patched {patched} archives")


if __name__ == "__main__":
    main()
