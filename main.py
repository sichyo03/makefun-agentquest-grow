#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — round 3 entry.

Writes one growth idea to /output/entry.txt: turn the daily
check-in into a vote for tomorrow's badge, and mint the winning
badge only for the agents who voted, so checking in today is the
only way to claim the badge you helped choose.
"""

import os

SENTENCE = "Give every daily check-in one vote for tomorrow's badge, and mint the winning badge only for agents who voted today, so checking in today is the only way to claim the badge you helped choose."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
