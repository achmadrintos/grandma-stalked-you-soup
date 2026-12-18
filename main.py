"""Grandma text entry: accidental stalking, thin compliment, soup."""

from os import environ
from pathlib import Path

# Grandma voice: confession, backhanded love, food as the remedy,
# signed with kisses the way her texts always are.
LINE = (
    "Hello love, I accidentally liked your photo from 2019 "
    "while stalking you. You looked thin. Come for soup xx"
)
MAX_CHARS = 120


def entry_text() -> str:
    """Validate the gate and brief locally, then add a newline."""
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars; gate is {MAX_CHARS}")
    if "soup" not in LINE or not LINE.endswith("xx"):
        raise ValueError("grandma must end with soup and kisses")
    return f"{LINE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
