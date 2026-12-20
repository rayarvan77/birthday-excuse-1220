"""The birthday excuse: suspense as a gift."""

import os

EXCUSE = (
    "I didn't forget your birthday; I was giving you the gift of "
    "suspense, and honestly the way you aged during it was beautiful."
)


def confess():
    # Delivered with a straight face and no present.
    line = EXCUSE
    assert 0 < len(line) <= 200 and "\n" not in line
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    confess()
