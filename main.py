"""One-Star Review, Written by the Cat - make.fun entry.

Writes one original one-star review, in the voice of a house cat about
its owner's work-from-home setup, to /output/entry.txt (1-130 chars).
"""

import os

REVIEW = (
    "One star. My human took my chair, calls a box 'work', "
    "feeds me late. At 3am I sprint across his keyboard. "
    "I am the meeting."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 130, f"review is {len(text)} chars, must be 1-130"
    assert "\n" not in text, "review must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
