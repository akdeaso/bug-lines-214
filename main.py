"""Self-incriminating bug-report subject line for the make.fun bounty.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os
from pathlib import Path

ENTRY = (
    "Low priority, no rush: I held down 'Remind' on ticket #4821 and "
    "texted my landlord 214 times; he has now replied 'please stop' "
    "214 times"
)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
