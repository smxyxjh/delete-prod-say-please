"""One-line entry: an apology for deleting the production database.

The sentence lives here as a constant so it can be reviewed at a
glance. Before anything is written out, the script re-checks the
entry rules (exactly one line, between 1 and 280 characters), then
saves the text to the output file and prints it back as proof.
"""

from pathlib import Path

# The apology itself, word for word. The escalating offers after the
# colon are deliberate; resist the urge to shorten them.
LINE = (
    "Terribly sorry: I have deleted the production database. Please accept "
    "my apologies, a full incident report, and a complimentary masterclass "
    "in why we back things up."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 280


def check_entry(text: str) -> str:
    """Validate ``text`` against the one-line entry rules.

    Returns the text unchanged when it passes. Raises ``ValueError``
    with a specific reason when it is multi-line, empty, or over the
    280-character ceiling.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line; found a line break")
    if "\t" in text:
        raise ValueError("entry must use plain spaces, not tab characters")
    length = len(text)
    if length < MIN_LENGTH:
        raise ValueError("entry is empty; at least one character is required")
    if length > MAX_LENGTH:
        raise ValueError(f"entry is {length} characters; the limit is {MAX_LENGTH}")
    return text


def save_entry(text: str, destination: Path = OUTPUT_PATH) -> Path:
    """Persist the validated entry, creating the output folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    return destination


def main() -> None:
    """Run the checks, write the entry file, and echo the final line."""
    entry = check_entry(LINE)
    save_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
