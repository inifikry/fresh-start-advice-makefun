#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to /output/entry.txt.
"""

import os

LINE = "Finish one small thing before lunch, and let that be your fresh start; the rest can wait until tomorrow."


def main() -> None:
    # Gate check, same rule as the competition gate: UTF-8 text,
    # 1-120 characters, a single line, not only white space.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
