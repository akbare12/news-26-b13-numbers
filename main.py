#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261126 (account b13, numbers, V11).

The image is rendered at build time by gen.py (Pillow) and committed as
entry.png. This program is standard-library only: it just copies that file
into MAKEFUN_OUTPUT_DIR so the grader (stdlib-only sandbox) can run it.
"""
import os
import shutil
import sys


def repo_root():
    """Directory holding this file (the repo root at the submitted commit)."""
    here = os.path.abspath(__file__)
    return os.path.dirname(here)


def output_path():
    """Destination file inside the grader-provided output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def check_png(path):
    """The gate only accepts a whole PNG (or JPEG); refuse a truncated copy."""
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    if head[:2] == b"\xff\xd8":
        return "jpeg"
    return ""


def main():
    src = os.path.join(repo_root(), "entry.png")
    dst = output_path()
    if not os.path.isfile(src):
        print("missing source image: " + src, file=sys.stderr)
        return 1
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    kind = check_png(dst)
    if kind not in ("png", "jpeg"):
        print("output is not a PNG or JPEG image", file=sys.stderr)
        return 1
    size = os.path.getsize(dst)
    if size <= 0 or size > 1048576:
        print("bad output size: %d bytes" % size, file=sys.stderr)
        return 1
    print("wrote %s (%s, %d bytes)" % (dst, kind, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
