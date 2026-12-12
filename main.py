"""Write a one-line loading-screen tip to the entry output file."""

import os

LINE = (
    "Loading tip: Nobody is coming to organize your life, but the laundry "
    "basket is patient, the inbox is immortal, and rent has perfect attendance."
)
MAX_CHARS = 160
MAX_WORDS = 25
REQUIRED_WORDS = ("Loading tip:", "laundry", "inbox", "rent")


def validate(text):
    """Check that the line satisfies the entry constraints."""
    assert text, "line must not be empty"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert len(text) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert len(text.split()) <= MAX_WORDS, f"line exceeds {MAX_WORDS} words"
    assert text == text.strip(), "line must not have surrounding whitespace"
    assert text.endswith("."), "line must end with a full stop"
    for word in REQUIRED_WORDS:
        assert word in text, f"required phrase missing: {word}"


def main():
    validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
