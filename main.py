"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (at most 199 characters) to /output/entry.txt: a Yelp-style
review of living with its owner, from the dog's point of view.
"""

import os
import sys

ENTRY = (
    "★★★☆☆ He named me Deb after his ex Debra; drunk, he calls me Debra "
    "and apologizes with ribeye. Eleven apologies eaten. "
    "May he never get over her; the rent here is excellent."
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Enforce the sealed gate: one line, 1..199 chars, no trailing newline."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> int:
    line = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
