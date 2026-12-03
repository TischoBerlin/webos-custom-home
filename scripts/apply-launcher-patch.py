#!/usr/bin/env python3
"""Patch a local, unpacked launcher copy; never run this on the TV."""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import os

BEFORE = "af9cb2c658484c76c3148c1e900b39e83fd910e5ae1033dda6ff8c8a75538269"
AFTER = "d1ab20042d08a718db211607221239b2dc3cfe238d37949e2d0279d5eafccfa8"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/apply-launcher-patch.py LOCAL_APP_DIRECTORY")
    target = pathlib.Path(sys.argv[1]).resolve() / "assets" / "app.js"
    original = target.read_bytes()
    if digest(original) != BEFORE:
        sys.exit("Original SHA-256 mismatch; no files changed.")
    patch = pathlib.Path(__file__).resolve().parents[1] / "patches" / "launcher.patch"
    with tempfile.TemporaryDirectory() as work:
        candidate = pathlib.Path(work) / "assets" / "app.js"
        candidate.parent.mkdir()
        candidate.write_bytes(original)
        subprocess.run(["patch", "--batch", "--forward", "--fuzz=0", "-p1", "-i", str(patch)], cwd=work, check=True)
        result = candidate.read_bytes()
        if digest(result) != AFTER:
            sys.exit("Patched SHA-256 mismatch; no files changed.")
    if target.read_bytes() != original:
        sys.exit("Input changed during processing; no files changed.")
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
        name = temp.name
        try:
            temp.write(result)
            temp.close()
            os.chmod(name, target.stat().st_mode & 0o777)
            os.replace(name, target)
        finally:
            if os.path.exists(name):
                os.unlink(name)
    print("Patched SHA-256 verified:", AFTER)

if __name__ == "__main__":
    main()
