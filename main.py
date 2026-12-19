#!/usr/bin/env python3
"""Write the smart-fridge family-group-chat entry to /output/entry.txt.

The entry is a single sentence of at most 180 characters: the message a
smart fridge sends the family group chat after the fourth 2 AM door
opening. The script validates the entry before writing it and verifies
the file by reading it back afterwards.
"""

from pathlib import Path
import re
import sys

ENTRY = (
    "Family update, 2:17 AM, visit four: the same leftovers haven't "
    "changed—you're not looking for a snack anymore, you're visiting one."
)
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Raise ValueError unless the entry meets every contest constraint."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must fit on a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")

    # Exactly one sentence: one terminal punctuation mark, at the very end,
    # and no other sentence-ending punctuation anywhere before it. (The
    # colon in "2:17" and the commas are fine; abbreviations are not used.)
    if entry[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    if re.search(r"[.!?]", entry[:-1]):
        raise ValueError("entry must be exactly one sentence")

    # The brief, checked piece by piece: a family-group-chat framing, the
    # specific 2 AM moment, the fourth visit, and the unchanged leftovers
    # that carry the punchline.
    required = ["Family update", "2:17 AM", "visit four", "same leftovers"]
    missing = [phrase for phrase in required if phrase not in entry]
    if missing:
        raise ValueError(f"entry is missing required detail: {missing}")

    # Clean family English: plain ASCII letters/punctuation only (plus the
    # em dash), no markup, links, or placeholder text.
    if not re.fullmatch(r"[A-Za-z0-9 ,:.'—-]+", entry):
        raise ValueError("entry contains unexpected characters")


def main() -> int:
    validate(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and confirm the file holds exactly the validated sentence:
    # one line, one trailing newline, nothing else.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError("readback does not match the validated entry")
    validate(written.strip())
    # The joke needs the escalation to land before the punchline:
    # "visit four" must appear before "visiting one".
    assert ENTRY.index("visit four") < ENTRY.index("visiting one")

    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars, 1 sentence):")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
