#!/usr/bin/env python3
import posixpath
import subprocess
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patch_assets import NEW, NEW_WIDE, OLD, OLD_WIDE, SHORT, patch_c_strings, patch_file


def test_rootfs_shm_prefix():
    archive = Path(__file__).resolve().parents[1] / "app/app/src/main/assets/rootfs.tzst"
    libc = subprocess.check_output(["tar", "--zstd", "-xOf", str(archive), "./usr/lib/libc.so.6"])
    prefix = NEW + b"/tmp/shm/"
    assert len(prefix) == 45
    assert b"\0" not in prefix
    assert prefix + b"\0" in libc
    assert SHORT + b"/tmp/shm/" not in libc


def main():
    test_rootfs_shm_prefix()
    assert len(NEW) == len(OLD), "guest path alias must preserve binary prefix lengths"
    assert posixpath.normpath(NEW.decode()) == SHORT.decode()
    data, count = patch_c_strings(OLD + b"/a:" + OLD + b"/b\0tail", OLD, NEW)
    assert count == 2
    assert OLD not in data
    assert data.startswith(NEW + b"/a:" + NEW + b"/b\0")
    assert len(data) == len(OLD + b"/a:" + OLD + b"/b\0tail")

    suffix = b"/lib/libc.so.6\0tail"
    data, count = patch_c_strings(OLD + suffix, OLD, NEW)
    assert count == 1
    assert data == NEW + b"/lib/libc.so.6\0tail"

    shm_prefix, count = patch_c_strings(OLD + b"/tmp/shm/\0", OLD, NEW)
    assert count == 1
    assert shm_prefix == NEW + b"/tmp/shm/\0"
    assert len(shm_prefix) == 46
    wide_suffix = "/lib/libc.so.6\0".encode("utf-16le")
    data, count = patch_c_strings(OLD_WIDE + wide_suffix, OLD_WIDE, NEW_WIDE)
    assert count == 1
    assert data.startswith(NEW_WIDE + "/lib/libc.so.6\0".encode("utf-16le"))
    assert len(data) == len(OLD_WIDE + wide_suffix)

    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        text = root / "fonts.conf"
        text.write_text(f"<dir>{OLD.decode()}/usr/share/fonts</dir>")
        assert patch_file(text) == 1
        assert OLD not in text.read_bytes()
        assert NEW in text.read_bytes()

        binary = root / "driver.so"
        binary.write_bytes(b"header\0" + OLD + b"/tmp/socket\0footer")
        assert patch_file(binary) == 1
        assert OLD not in binary.read_bytes()
        assert NEW in binary.read_bytes()
        assert binary.read_bytes().endswith(b"footer")

        cache = root / "ld.so.cache"
        cache.write_bytes(OLD)
        assert patch_file(cache) == 1
        assert not cache.exists()

    print("asset patch self-check passed")


if __name__ == "__main__":
    main()
