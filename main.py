#!/usr/bin/env python3
"""One-Line Memecoin Pitch — $SNOOZE.

Writes the entry text to /output/entry.txt.
The pitch is a single sentence; the program writes it verbatim.
"""

import os

PITCH = "$SNOOZE: the only asset backed by the nine minutes between your alarm and your actual life, compounding daily while you sleep on it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
