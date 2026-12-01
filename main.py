"""The Solana One-Liner Open -- program/v1 entry.

Writes one line of copy pitching Solana to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validates the 1-200 character gate, and reads
the file back to confirm the bytes are exactly what was written.
Standard library only; deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Solana moves money like a text message: send it anywhere on Earth "
    "and it lands before you put your phone down, for less than a cent."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the gate: 1-200 characters, one line, not only whitespace."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise RuntimeError("read-back mismatch: entry.txt differs from ENTRY")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
