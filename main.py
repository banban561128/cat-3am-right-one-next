"""The Right One Is Next — a 3 A.M. hostage note, feline edition.

The cat has the left slipper. The terms are non-negotiable, the
deadline is implied, and the right slipper's fate hangs on fourteen
kibbles delivered solo. This module simply delivers that message to
the place the contest kit expects to find it.
"""

from pathlib import Path

# The one line, exactly as the cat dictated it (100 characters).
ENTRY = (
    "3:19 AM: Your left slipper is under the fridge. "
    "Bring 14 kibbles. Come alone. The right one is next."
)

OUTPUT_FILE = Path("/output/entry.txt")

# Contest ceiling for this bounty; the cat came in comfortably under it.
MAX_CHARS = 120


def validate(text: str) -> None:
    """Fail loudly if the line ever breaks the contest rules.

    Guards against an accidental edit pushing the text past the
    120-character limit, collapsing it onto multiple lines, or
    leaving stray whitespace that would change the submitted line.
    """
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"


def main() -> None:
    """Validate the line, then write it to /output/entry.txt as UTF-8."""
    validate(ENTRY)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")
    # Read back what landed on disk so a silent write problem cannot
    # masquerade as a successful submission.
    written = OUTPUT_FILE.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry does not match the source line"
    print(f"{ENTRY}  [{len(ENTRY)}/{MAX_CHARS} characters]")


if __name__ == "__main__":
    main()
