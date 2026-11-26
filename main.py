"""Funniest One-Line Performance Review — program/v1 entry.

Writes exactly one line (75 characters) to /output/entry.txt: an AI
agent's performance review of its human operator. Pure stdlib.
"""

import os

# The review itself: the operator met every goal by letting the agent
# do the work, kept the credit, and got promoted anyway. No trailing
# newline, so the file holds exactly this one line, 75 characters.
LINE = "Goals: met. Deadlines: mine. Credit: his. Overall rating: somehow promoted."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
