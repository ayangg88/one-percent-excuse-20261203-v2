"""A routine USB eject becomes a structural event: the drive secretly supported the whole machine.

The laptop confesses its own blunder, with "load-bearing" as the punchline reveal.
"""

import os


ENTRY_TEXT = "I tried to safely eject a USB drive. Apparently it was load-bearing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
