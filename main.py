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


def main() -> None:
    """Write the entry text to /output/entry.txt as UTF-8."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
