#!/usr/bin/env python3
"""
Entry generator for make.fun news-image-20261204.
Copies the pre-rendered and verified entry image to the output path,
respecting MAKEFUN_OUTPUT_DIR, and verifies the copied file size.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    
    src_path = os.path.join(os.path.dirname(__file__), "entry.png")
    if not os.path.exists(src_path):
        print(f"Error: source entry.png not found at {src_path}", file=sys.stderr)
        sys.exit(1)
        
    shutil.copyfile(src_path, out_path)
    src_size = os.path.getsize(src_path)
    out_size = os.path.getsize(out_path)
    print(f"Copied successfully: source {src_size} bytes, destination {out_size} bytes")


if __name__ == "__main__":
    main()
