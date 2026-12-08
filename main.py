#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You (make.fun).

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = "He keeps a sourdough starter alive for a year. Me? I get whatever is left in his glass."

# Gate self-check (mirrors the sealed scorer): 1-199 chars, one line, UTF-8.
assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
LINE.encode("utf-8")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
