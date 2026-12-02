#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun bounty entry.

Writes one line of text: the funniest excuse for being late to work.
"""

import os

LINE = "Sorry I'm late \u2014 I got stuck behind a hearse and it felt wrong to overtake the dead before 9am."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
