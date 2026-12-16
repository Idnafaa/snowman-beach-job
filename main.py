#!/usr/bin/env python3
"""Snowman on his first beach job -- entry delivery.

One original square cartoon ships with this repository: a snowman who
signed up to sell ice cream on a blazing beach, standing in a kiddie
pool of ice cubes, thumbs up, sunglasses sliding down his carrot nose,
melting everywhere and pretending very hard that he is not.

The competition gate reads a single file, ``entry.png``, and wants a
whole PNG or JPEG of at most 1 MiB at exactly 1024 by 1024 pixels.
So this script does three small things, in order:

1. load ``snowman.jpg`` from beside itself,
2. prove it fits the gate (JPEG framing, byte ceiling, real dimensions
   read out of the start-of-frame segment, not trusted from a name),
3. write those exact bytes to ``entry.png`` in the output directory
   the harness names -- ``MAKEFUN_OUTPUT_DIR`` first, ``OUTPUT_DIR``
   second, ``/output`` when neither is set.

Standard library only, no network, no randomness: every run hands the
judge the identical picture.
"""

import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "snowman.jpg"
SIDE = 1024
CEILING = 1_048_576  # 1 MiB, the gate's byte cap

# Start-of-frame markers: the JPEG segments that declare width/height.
FRAME_MARKERS = frozenset(
    (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
     0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF)
)


class GateProblem(Exception):
    """The bundled picture would not pass the gate; say why and stop."""


def frame_size(blob):
    """Return (width, height) by walking JPEG segments to the frame."""
    if blob[:2] != b"\xff\xd8":
        raise GateProblem("snowman.jpg lacks a JPEG opening marker")
    at = 2
    while at + 9 <= len(blob):
        if blob[at] != 0xFF:
            raise GateProblem("JPEG segment trail breaks at byte %d" % at)
        marker = blob[at + 1]
        if marker in FRAME_MARKERS:
            height, width = struct.unpack_from(">HH", blob, at + 5)
            return width, height
        step = struct.unpack_from(">H", blob, at + 2)[0]
        if step < 2:
            raise GateProblem("JPEG segment at byte %d has no length" % at)
        at += 2 + step
    raise GateProblem("no JPEG frame segment declares a size")


def load_picture():
    """Read the artwork and check every number the gate will check."""
    blob = PICTURE.read_bytes()
    if len(blob) > CEILING:
        raise GateProblem(
            "snowman.jpg is %d bytes; the gate caps entries at %d"
            % (len(blob), CEILING))
    if blob[-2:] != b"\xff\xd9":
        raise GateProblem("snowman.jpg is missing its JPEG end marker")
    width, height = frame_size(blob)
    if width != SIDE or height != SIDE:
        raise GateProblem(
            "snowman.jpg measures %dx%d; the gate wants %dx%d"
            % (width, height, SIDE, SIDE))
    return blob


def destination():
    """Where entry.png belongs, harness variables in priority order.

    The make.fun-specific variable outranks the generic one; with
    neither set the sealed run's /output is the landing spot.
    """
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        named = os.environ.get(variable, "").strip()
        if named:
            return Path(named)
    return Path("/output")


def deliver():
    blob = load_picture()
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    target.write_bytes(blob)
    return target, len(blob)


def main():
    try:
        target, size = deliver()
    except (OSError, GateProblem) as trouble:
        print("entry not delivered: %s" % trouble, file=sys.stderr)
        return 1
    print("%s ready: %d bytes, %dx%d JPEG" % (target, size, SIDE, SIDE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
