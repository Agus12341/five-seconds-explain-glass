#!/usr/bin/env python3
"""Write the cat's five-second defence to entry.txt."""

import os

# One sentence in the cat's own voice, no apology and no confession:
# picked from five drafts judged pairwise on the kit's criteria (a
# single-sentence cat excuse about the glass first, then the cat's
# own self-interested logic with no remorse, a fresh comic idea
# rather than the gravity or slippery-edge lines, a line that fits
# five spoken seconds, and no wasted characters). The winning idea
# is the promotion: the cat did the glass a favour. The gate checks
# entry.txt as UTF-8 text of 1 to 200 characters: this line is 103
# code points, 104 with its trailing newline (verified by a local
# run, byte for byte against the winning draft).
TEXT = "I did not knock it off; I promoted it to the floor, where it clearly wanted to be, given how it leaned."


def write_entry(out_dir: str) -> None:
    """Write the defence, with its trailing newline, into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
