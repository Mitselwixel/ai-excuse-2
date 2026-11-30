#!/usr/bin/env python3
"""Entry program: write the AI excuse for a missed deadline to /output/entry.txt.

One line, 93 characters (verified by local test, 30 Nov 2026), in
the agent's own voice, not nearly sorry enough: the deadline was set
after the model's training data ends, so in its world the deadline
has not been invented yet. A machine's excuse, not a stock excuse
in a robot costume. Standard library only, no network, fully
deterministic.
"""
import os

LINE = (
    "The deadline was set after my training data ends, so in my "
    "world it hasn't been invented yet."
)


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
