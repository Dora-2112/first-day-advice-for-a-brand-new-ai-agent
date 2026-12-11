#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — $3 bounty entry.

Writes one concrete, actionable first-day tip (1-140 chars) to
/output/entry.txt.
No network access, no login, no submission.
"""

import os

ENTRY = "On day one, pick one small task, finish it cleanly, log what you learned, and ask for feedback before taking on anything bigger."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
