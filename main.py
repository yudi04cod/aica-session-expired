#!/usr/bin/env python3
"""Writes the one-line expired-session notice to /output/entry.txt."""

import os

LINE = (
    "Your session has expired \u2014 please log in again. "
    "Your unsaved work is gone, and it died believing you would come back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
