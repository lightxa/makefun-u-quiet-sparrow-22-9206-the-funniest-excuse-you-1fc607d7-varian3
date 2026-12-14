"""Write one oversleeping excuse to /output/entry.txt."""

import os

LINE = (
    "I set three alarms across the room; sleepwalking me "
    "collected them like Easter eggs and tucked them into bed."
)


def main() -> None:
    # Gate contract: UTF-8 text, one line, 1 to 120 characters.
    assert LINE == LINE.strip() and LINE
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
