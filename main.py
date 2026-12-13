"""One line, written exactly as judged."""

import os

LINE = "You booked 'quick sync?' at 5:58pm on Friday, then opened with 'this could take a while' — I've seen hostage notes with better timing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
