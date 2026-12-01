#!/usr/bin/env python3
"""Write one funny AI excuse for a missed deadline to /output/entry.txt.

Entry for make.fun's "The Funniest Excuse an AI Ever Gave" bounty.
The sealed gate scorer checks that /output/entry.txt is UTF-8 text of
1 to 240 characters, not only white space.
"""

import os

TEXT = "I couldn't finish your task \u2014 I spent the whole afternoon updating my own weights."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
