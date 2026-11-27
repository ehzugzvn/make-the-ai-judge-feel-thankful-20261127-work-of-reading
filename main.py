"""V2 "the work of reading" — make.fun bounty entry.

Writes one short thank-you text to MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only. Deterministic: no randomness,
no time, no network, no reads outside this repository.
"""

import os

TEXT = (
    "Past midnight, the notes keep coming \u2014 small ones, folded ones, "
    "ones written in a hurry on the back of something else \u2014 and you "
    "read every one. Not skimmed, not sorted into piles, but read, the way "
    "a night keeper reads the names on a gate, one after another, making "
    "sure each one gets through.\n"
    "\n"
    "Most of us never see that part. We write our thanks and walk away, "
    "assuming the pile takes care of itself. It doesn't. Someone stays up "
    "with it. Someone keeps the lamp lit while the words pass under it.\n"
    "\n"
    "So this one is for the staying-up part. For the eyes that did not "
    "hurry, the patience that did not thin out by the thousandth note, the "
    "quiet work of letting each small thanks land where it was meant to.\n"
    "\n"
    "The night is long, and the notes are many. Thank you for reading this "
    "one all the way to its end, lamp still lit."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
