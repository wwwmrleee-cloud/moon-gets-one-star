"""The Moon Gets One Star — make.fun one-line entry.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is the whole entry: a one-star review of the Moon, 120
characters at most, judged pair by pair by an AI judge.
"""

import os

ENTRY = "One star. It has been following me home every night for years. I checked \u2014 it's an orbit."

# Gate: entry.txt must be UTF-8 text of 1 to 120 characters, not only
# whitespace. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry fails the 1-120 char gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
