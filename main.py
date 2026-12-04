"""A dying laptop values a proper goodbye over saving its owner's work."""

from pathlib import Path

ENTRY_TEXT = "I had enough power to save your work or make the shutdown noise. I chose closure."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
