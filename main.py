"""Write the pillow's midnight text for the make.fun entry."""

import os
from pathlib import Path

ENTRY = (
    "Stop hugging me only after your ex texts. "
    "I'm a pillow, not a rebound with stuffing."
)
MAX_CHARS = 140


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line without tabs")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    if "pillow" not in entry.lower():
        raise ValueError("entry must keep the pillow in character")
    if "stuffing" not in entry.lower():
        raise ValueError("entry must land the stuffing punchline")
    if "ex texts" not in entry.lower():
        raise ValueError("entry must keep the midnight-text setup")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
