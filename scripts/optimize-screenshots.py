#!/usr/bin/env python3
"""Check or optimize PNG screenshots under docs/assets with Pillow.

Compresses truecolor screenshots (> --min-bytes, default 30 KB) using
visually lossless 256-color Median-Cut palette quantization plus level-9 zlib
optimization. Already palette-indexed PNGs (mode "P") are skipped so repeated
runs and pre-commit hooks remain idempotent without quality degradation.
Transparent RGBA assets keep lossless PNG optimization only.
"""

from __future__ import annotations

import argparse
import io
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from typing import Iterable

from PIL import Image

ASSETS = Path("docs/assets")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def changed_paths(base: str) -> list[str]:
    """Include committed, staged, unstaged and untracked assets, even with spaces."""

    def git(*args: str) -> bytes:
        return subprocess.check_output(["git", *args])

    ancestor = git("merge-base", "--", base, "HEAD").strip().decode("ascii")
    tracked = git(
        "diff", "--name-only", "-z", "--no-renames", "--diff-filter=ACM",
        ancestor, "--", str(ASSETS),
    )
    new = git("ls-files", "--others", "--exclude-standard", "-z", "--", str(ASSETS))
    return [os.fsdecode(name) for name in (tracked + new).split(b"\0") if name]


def iter_png_paths(inputs: list[str] | None) -> Iterable[Path]:
    if inputs is not None:
        seen: set[Path] = set()
        for raw in inputs:
            p = Path(raw)
            if p.is_symlink() or not p.is_file() or p.suffix.lower() != ".png":
                continue
            resolved = p.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            yield p
        return

    for p in sorted(ASSETS.rglob("*")):
        if p.is_symlink() or not p.is_file() or p.suffix.lower() != ".png":
            continue
        yield p


def compress_png(path: Path, *, colors: int) -> bytes | None:
    """Return optimized PNG bytes, or None if already indexed/optimal."""
    with Image.open(path) as im:
        im.load()
        if im.mode == "P":
            # Already palette-indexed: skip to keep compression strictly idempotent.
            return None

        target: Image.Image
        if im.mode == "RGBA":
            min_alpha, _ = im.getchannel("A").getextrema()
            if min_alpha == 255:
                # Fully opaque RGBA screenshot -> quantize as RGB.
                target = im.convert("RGB").quantize(
                    colors=colors, method=Image.Quantize.MEDIANCUT
                )
            else:
                # Preserve true transparency with lossless re-compression only.
                target = im
        elif im.mode == "RGB":
            target = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
        else:
            target = im.convert("RGB").quantize(
                colors=colors, method=Image.Quantize.MEDIANCUT
            )

        buf = io.BytesIO()
        target.save(buf, format="PNG", optimize=True, compress_level=9)
        return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "fix"))
    parser.add_argument(
        "paths",
        nargs="*",
        help="Optional PNG file paths to inspect (defaults to all PNGs under docs/assets)",
    )
    parser.add_argument(
        "--changed-since",
        metavar="REF",
        help="Only inspect working-tree PNGs changed since the merge base of REF and HEAD",
    )
    parser.add_argument(
        "--min-bytes",
        type=int,
        default=30_000,
        help="Skip PNGs smaller than or equal to this byte size (default: 30000)",
    )
    parser.add_argument(
        "--min-savings-percent",
        type=float,
        default=10.0,
        help="Minimum size reduction percentage required to replace/flag a file (default: 10.0)",
    )
    parser.add_argument(
        "--colors",
        type=int,
        default=256,
        help="Maximum palette size for Median-Cut quantization (default: 256)",
    )
    args = parser.parse_args()
    if args.min_bytes < 0:
        parser.error("--min-bytes must be non-negative")
    if not (2 <= args.colors <= 256):
        parser.error("--colors must be between 2 and 256")

    checked = savings = improvements = errors = 0
    paths = args.paths or None
    if args.changed_since is not None:
        if paths:
            parser.error("specify either --changed-since or explicit PNG paths")
        try:
            paths = changed_paths(args.changed_since)
        except (FileNotFoundError, subprocess.CalledProcessError):
            parser.error(f"cannot compare with {args.changed_since!r}. Check the Git ref and history.")
    for path in iter_png_paths(paths):
        original = path.stat().st_size
        if original <= args.min_bytes:
            continue
        with path.open("rb") as fh:
            if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
                print(f"Skipping non-PNG file: {path}")
                continue

        checked += 1
        try:
            optimized_bytes = compress_png(path, colors=args.colors)
        except Exception as exc:
            errors += 1
            print(f"Could not optimize {path}: {exc}")
            continue

        if optimized_bytes is None:
            continue

        optimized = len(optimized_bytes)
        delta = original - optimized
        pct = (delta / original) * 100.0 if original else 0.0
        if delta <= 0 or pct < args.min_savings_percent:
            continue

        if args.mode == "fix":
            fd, tmp_name = tempfile.mkstemp(prefix=".opt-", suffix=".png", dir=path.parent)
            tmp_path = Path(tmp_name)
            try:
                with os.fdopen(fd, "wb") as out:
                    out.write(optimized_bytes)
                shutil.copymode(path, tmp_path)
                os.replace(tmp_path, path)
            except Exception:
                tmp_path.unlink(missing_ok=True)
                raise

        improvements += 1
        savings += delta
        print(f"{path}: {original:,} → {optimized:,} bytes (-{pct:.1f}%)")

    verb = "Potential savings" if args.mode == "check" else "Saved"
    print(
        f"Checked {checked} PNG(s). {verb}: {savings:,} bytes across {improvements} file(s)."
    )
    if args.mode == "check" and improvements:
        if args.changed_since is not None:
            print(f"Run `make images-fix BASE={args.changed_since}` to optimize the changed screenshots.")
        elif paths:
            print("Run `make images-fix` with the same FILES selection to optimize these screenshots.")
        else:
            print("Run `make images-fix` to optimize all screenshots.")
    return int(bool(errors or (args.mode == "check" and improvements)))


if __name__ == "__main__":
    raise SystemExit(main())
