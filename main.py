"""Standup Alibi Sprint entry writer.

Writes the competition entry text to ``entry.txt`` inside the output
directory given by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
Standard library only, no network access, no reads outside the repo.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "My Wi-Fi died mid-sentence, so I spent the standup nodding at "
    "a frozen screen while my router reconsidered its life choices."
)


def read_entry_text() -> str:
    """Return the exact entry text for the competition."""
    return ENTRY_TEXT


def resolve_output_dir() -> Path:
    """Return the output directory from the environment or the default."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw)
    return Path("/output")


def write_entry_file(output_dir: Path, text: str) -> Path:
    """Write ``text`` as UTF-8 to ``entry.txt`` under ``output_dir``.

    Creates the directory when needed and adds no trailing newline.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    return target


def validate_entry_text(text: str) -> None:
    """Fail if the entry text is outside the 1-180 character gate."""
    if not 1 <= len(text) <= 180:
        raise ValueError(
            f"Entry text must be 1-180 characters, got {len(text)}"
        )


def main() -> int:
    text = read_entry_text()
    validate_entry_text(text)
    output_dir = resolve_output_dir()
    target = write_entry_file(output_dir, text)
    print(f"Wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
