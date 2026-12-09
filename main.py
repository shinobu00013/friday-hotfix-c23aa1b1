#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt: a commit message that
reverts a Friday 5pm deploy before it becomes Monday's postmortem.

Stdlib only. Deterministic: same output on every run.
"""

import os

LINE = "hotfix: undoing my 5pm Friday deploy before it becomes Monday's postmortem"


def main() -> None:
    # Gate: one line, UTF-8, 1-180 chars.
    assert 1 <= len(LINE) <= 180, "entry line out of gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
