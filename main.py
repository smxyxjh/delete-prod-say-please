"""One-line entry: the polite production-database apology."""

from pathlib import Path

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "Terribly sorry: I have deleted the production database. Please accept "
    "my apologies, a full incident report, and a complimentary masterclass "
    "in why we back things up."
)


def check(text: str) -> str:
    assert text == text.strip() and "\n" not in text, "entry must be one clean line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
