# Life review, 2026 edition: the apology folder outlived every plan.
# Entry writer for the one-line review contest; limit is 200 chars.
import os
from pathlib import Path

ENTRY = "Three stars for effort: I answered \"almost done\" 47 times in March, and by December the apology had its own folder."
MAX_CHARS = 200
OUT_FILE = Path("/output/entry.txt")


def validate(text: str) -> str:
    cleaned = text.strip()
    assert cleaned == text, "no padding allowed around the review"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} over {MAX_CHARS}"
    return text


def main() -> None:
    line = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line + os.linesep, encoding="utf-8")
    print(f"life-review entry: {len(line)} chars -> {OUT_FILE}")


if __name__ == "__main__":
    main()
