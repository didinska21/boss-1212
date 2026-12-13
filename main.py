"""The message to the boss that stays in the drafts folder.

It concerns a Friday-evening meeting sold as quick, opened
as anything but, and timed with a precision usually found
in notes nobody wanted to receive.
"""

from pathlib import Path

BOOKING = "You booked 'quick sync?' at 5:58pm on Friday, then "
OPENING = "opened with 'this could take a while' — I've seen "
PUNCHLINE = "hostage notes with better timing."
LINE = BOOKING + OPENING + PUNCHLINE

# Sent to the harness, never to the boss.
TARGET = Path("/output/entry.txt")


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    publish()
