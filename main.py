#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

The world ends when the calendar's spare day is recalled for a
manufacturing defect. One line, written to /output/entry.txt.
"""

import os

LINE = "The world ends on Tuesday, 29 February 2028, when the calendar's spare day is recalled for a manufacturing defect."


def main():
    os.umask(0o22)
    os.makedirs("/output", exist_ok=True)
    # Exactly one line, no trailing newline: the judged entry text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
