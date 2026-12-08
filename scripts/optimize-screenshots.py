#!/usr/bin/env python3
"""Check or losslessly optimize large PNG screenshots under docs/assets."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ASSETS = Path("docs/assets")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "fix"))
    parser.add_argument("--oxipng", default="oxipng")
    parser.add_argument("--min-bytes", type=int, default=1_000_000)
    args = parser.parse_args()
    if args.min_bytes < 0:
        parser.error("--min-bytes must be non-negative")
    oxipng = shutil.which(args.oxipng)
    if not oxipng:
        parser.error("Oxipng is required; install it or set OXIPNG=/path/to/oxipng")

    checked = savings = improvements = errors = 0
    for path in sorted(ASSETS.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() != ".png":
            continue
        original = path.stat().st_size
        if original <= args.min_bytes:
            continue
        with path.open("rb") as image:
            if image.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
                print(f"Skipping non-PNG file: {path}")
                continue

        checked += 1
        # Keep fixes on the original filesystem so replacement is atomic.
        directory = path.parent if args.mode == "fix" else None
        with tempfile.TemporaryDirectory(dir=directory) as temp:
            output = Path(temp) / "optimized.png"
            result = subprocess.run(
                [oxipng, "-o", "4", "--out", str(output), str(path)],
                check=False,
                capture_output=True,
                text=True,
            )
            if result.returncode or not output.is_file():
                errors += 1
                print(f"Could not optimize {path}: {result.stderr.strip()}")
                continue
            optimized = output.stat().st_size
            if optimized >= original:
                continue
            if args.mode == "fix":
                shutil.copymode(path, output)
                os.replace(output, path)
            improvements += 1
            savings += original - optimized
            print(f"{path}: {original:,} → {optimized:,} bytes")

    verb = "Potential savings" if args.mode == "check" else "Saved"
    print(f"Checked {checked} PNG(s). {verb}: {savings:,} bytes across {improvements} file(s).")
    if args.mode == "check" and improvements:
        print("Run make images-fix and commit the optimized screenshots.")
    return int(bool(errors or (args.mode == "check" and improvements)))


if __name__ == "__main__":
    raise SystemExit(main())
