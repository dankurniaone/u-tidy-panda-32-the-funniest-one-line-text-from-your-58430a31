#!/usr/bin/env python3
"""Funniest one-line text from your alarm clock after the fifth snooze.

Five nine-minute snoozes after 6:00 land at 6:36: a 36-minute meeting.
"""

import os

LINE = "That's 6:00, 6:09, 6:18, 6:27, 6:36. You didn't oversleep, you held a 36-minute meeting with yourself and contributed nothing."


def main() -> None:
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(output_dir)
    targets.extend(["/output", "./output"])

    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
