"""A pocket lantern for the loading-screen tip entry.

The keeper below checks one sentence, carries it to the
requested shelf, and calls it out exactly once.
"""

import os
from pathlib import Path

LANTERN_SENTENCE = (
    "Loading tip: Nobody is coming to organize your life, but the laundry "
    "basket is patient, the inbox is immortal, and rent has perfect attendance."
)
LANTERN_CHAR_CEILING = 160
LANTERN_WORD_CEILING = 25
LANTERN_MUST_CARRY = ("Loading", "tip:")


class LanternKeeper:
    """Guard the sentence before it leaves the harbour."""

    def __init__(self, sentence):
        self.sentence = sentence

    def lantern_keeper_check(self):
        if not self.sentence.strip():
            raise ValueError("lantern arrived unlit and empty")
        if "\n" in self.sentence or "\r" in self.sentence:
            raise ValueError("lantern sentence must stay on one line")
        if len(self.sentence) > LANTERN_CHAR_CEILING:
            raise ValueError("lantern sentence overflowed its glass")
        if len(self.sentence.split()) > LANTERN_WORD_CEILING:
            raise ValueError("lantern sentence gathered too many words")
        for ember in LANTERN_MUST_CARRY:
            if ember not in self.sentence:
                raise ValueError(f"lantern sentence lost its ember: {ember}")
        return self.sentence


def carry_lantern_to_shelf(sentence):
    shelf = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(sentence + "\n", encoding="utf-8")
    return shelf


def raise_the_lantern():
    checked = LanternKeeper(LANTERN_SENTENCE).lantern_keeper_check()
    carry_lantern_to_shelf(checked)
    print(checked)
    return checked


if __name__ == "__main__":
    raise_the_lantern()
