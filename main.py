#!/usr/bin/env python3
"""news-image-20261127: write the entry image to the output directory.

Stdlib only. Copies entry.png (sitting next to this file) to
$MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when the variable
is unset. Deterministic: a plain byte copy, no regeneration.
After copying, verifies the copy is byte-identical (SHA-256) to the
source and exits non-zero on any mismatch.
"""
import hashlib
import os
import shutil
import sys


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    if sha256_file(src) != sha256_file(dst):
        print("ERROR: copied entry.png does not match source", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
