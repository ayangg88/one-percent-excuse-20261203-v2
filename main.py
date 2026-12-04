"""A laptop confesses to bungling a supposedly harmless USB eject.

The routine chore reveals that the drive secretly held the machine together;
"load-bearing" delivers the punchline as the laptop admits its own blunder.
"""

import os


ENTRY_TEXT = "I tried to safely eject a USB drive. Apparently it was load-bearing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
