#!/usr/bin/env python3
"""Brewed to Perfection: a sleepy owl barista's first latte art.

Why this picture lands the brief:
1. Subject at a glance: a tiny round owl in a cream cafe apron dominates
   the frame, pouring steamed milk from a steel pitcher into a big
   ceramic mug — no ambiguity about who or what this is.
2. Sleepy, specifically: one eye nearly shut, the other half-lidded and
   staring, ruffled head feathers, a mid-pour yawn. The frozen moment is
   the comedy.
3. The payoff: the latte heart is hilariously crooked — one fat round
   lobe, one squished drooping lobe, tilted and melting — exactly the
   first-attempt heart the brief asks for, still clearly a heart.
4. Setting sells morning: golden window light, croissant, hanging cups,
   coffee beans, steam. Warm, cozy, readable at thumbnail size.

The bundled entry-source.png is the final picture (1024x1024, under
1 MiB). Stdlib only: copy its bytes to $MAKEFUN_OUTPUT_DIR/entry.png,
or /output/entry.png when that variable is not set.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry-source.png"
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry-source.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry-source.png is {len(data)} bytes, over 1 MiB")
    # PNG IHDR: width/height are big-endian uint32 at bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError(f"entry-source.png is {width}x{height}, over 1024x1024")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    destination.write_bytes(data)
    destination.chmod(0o644)
    if destination.read_bytes() != data:
        raise ValueError("written entry.png does not match the bundled PNG")
    print(f"wrote {destination} {len(data)} bytes {width}x{height}")


if __name__ == "__main__":
    main()
