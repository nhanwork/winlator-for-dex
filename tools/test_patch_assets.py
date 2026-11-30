#!/usr/bin/env python3
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patch_assets import NEW, NEW_WIDE, OLD, OLD_WIDE, patch_c_strings, patch_file


def main():
    data, count = patch_c_strings(OLD + b"/a:" + OLD + b"/b\0tail", OLD, NEW)
    assert count == 2
    assert OLD not in data
    assert data.startswith(NEW + b"/a:" + NEW + b"/b\0")
    assert len(data) == len(OLD + b"/a:" + OLD + b"/b\0tail")

    suffix = b"/lib/libc.so.6\0tail"
    data, count = patch_c_strings(OLD + suffix, OLD, NEW)
    assert count == 1
    assert data == NEW + b"/lib/libc.so.6\0" + b"\0" * (len(OLD) - len(NEW)) + b"tail"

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
