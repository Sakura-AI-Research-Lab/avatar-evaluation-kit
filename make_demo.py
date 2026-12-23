"""Build tiny synthetic masks for a CLI smoke test. No Blender assets needed."""
import argparse
from pathlib import Path

from score import VIEWS, VERSIONS


def make(folder):
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "SYNTHETIC.txt").write_text(
        "All masks and observations in this folder are synthetic test fixtures.\n",
        encoding="utf-8",
    )
    (folder / "measurements.csv").write_text(
        "character,version,frames,clipped_frames,edit_minutes\n"
        "synthetic_01,first,100,10,15\n"
        "synthetic_01,revised,100,4,8.5\n",
        encoding="utf-8",
    )
    # A geometric cutout with an intentionally shifted head. One view regresses.
    offsets = {"reference": (0, 0, 0), "first": (0, 3, 2), "revised": (1, 1, 0)}
    for variant in ("reference",) + VERSIONS:
        dest = folder / "synthetic_01" / variant
        dest.mkdir(parents=True)
        for view, shift in zip(VIEWS, offsets[variant]):
            raw = bytearray()
            for y in range(32):
                for x in range(32):
                    half_width = 4 if view == "side" else 8
                    head = (x - 15 - shift)**2 + (y - 9)**2 <= 36
                    body = 14 <= y <= 27 and abs(x - 15) <= half_width
                    raw.append(255 if head or body else 0)
            (dest / (view + ".pgm")).write_bytes(b"P5\n32 32\n255\n" + raw)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_folder", type=Path)
    args = parser.parse_args()
    try:
        make(args.new_folder)
    except OSError as exc:
        parser.error(str(exc))
