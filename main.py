"""Product Photo Prompt Formula.

Writes a paste-ready fill-in template and one filled, shootable
example to /output/entry.txt. All photography decisions are locked
as named slots, so reuse needs only one or two swaps.
"""

import os

TEXT = (
    "FORMULA: Studio e-commerce photo of [PRODUCT], centered on [SURFACE] "
    "against [BACKGROUND], lit by [LIGHTING], shot from [CAMERA ANGLE] "
    "with [LENS + APERTURE], [STYLE], [SHADOW], sharp label, true colors, "
    "[ASPECT RATIO], no hands, no added text.\n"
    "EXAMPLE: Studio e-commerce photo of a small amber honey jar, centered "
    "on pale oak against a warm cream seamless backdrop, lit by a soft "
    "window key from the left with a white fill card on the right, shot "
    "from 30 degrees above with an 85mm lens at f/8, clean artisanal "
    "catalog style, soft contact shadow, sharp label, true colors, 4:5, "
    "no hands, no added text."
)


def _write(path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


def main():
    os.makedirs("/output", exist_ok=True)
    _write("/output/entry.txt")
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        _write(local)
    except OSError:
        pass


if __name__ == "__main__":
    main()
