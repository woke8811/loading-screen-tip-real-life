"""One-liner entry for make.fun: Funniest Loading Screen Tip for Real Life.

The entry is deliberately kept as one exact line. ``validate`` guards the
bounty limits before anything is written, so a careless edit fails loudly
instead of producing an over-length submission.
"""
import os

LINE = 'Loading tip: Nobody is coming to organize your life, but the laundry basket is patient, the inbox is immortal, and rent has perfect attendance.'
MAX_CHARS = 160
MAX_WORDS = 25
# The joke needs its three adult-life villains named to land.
REQUIRED_WORDS = ("laundry", "inbox", "rent")


def validate(line: str) -> str:
    """Return the trimmed line, raising if it breaks any bounty rule."""
    cleaned = line.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be a single line"
    assert len(cleaned) <= MAX_CHARS, f"{len(cleaned)} chars exceeds {MAX_CHARS}"
    assert len(cleaned.split()) <= MAX_WORDS, "word limit exceeded"
    for word in REQUIRED_WORDS:
        assert word in cleaned, f"tip must mention {word}"
    return cleaned


def main() -> None:
    line = validate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
