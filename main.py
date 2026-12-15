"""Write one technically true excuse for being late."""

import os

# The trick is the date, not the clock. Every alarm fired,
# every departure was early, and the calendar still won by
# quietly moving the meeting one day into the past.
LINE = (
    "I set 3 alarms, left twenty minutes early, and arrived "
    "exactly on time; the meeting was yesterday, so I am "
    "punctual by 1 day and late by 40 minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
