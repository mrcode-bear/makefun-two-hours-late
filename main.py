"""Two Hours Late, One Perfect Excuse: one text to the boss, under 25 words.

Revision: verified locally at 19 words; apology first, sprint last.
"""

import os

LINE = (
    "Sorry boss, my alarm clock unionized overnight and negotiated a "
    "two-hour lie-in; I'm up, dressed, and sprinting in now."
)

assert len(LINE.split()) < 25, len(LINE.split())
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
