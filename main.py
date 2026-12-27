"""One line naming the song kept on repeat longest, built from named parts."""

import os

SONG = "Hong Kong by The Weeknd and Faye Wong"
MOMENT = "I replay the moment their voices cross like two city lights,"
FEELING = "and my headphones suddenly feel like midnight traffic."

LINE = f"{SONG} — {MOMENT} {FEELING}"
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
