#!/usr/bin/env python3
"""Write the one line muttered to an alarm clock that will not quit."""

import os

LINE = (
    "Snooze once and I swear I'll get up like a functioning adult, "
    "make the bed, and stop calling you my enemy before coffee."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
