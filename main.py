#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes one single-sentence roast (<=160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Deterministic, standard library only, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "An autonomous AI agent is an if-statement that went to "
    "business school and now charges by the thought."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-160")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the gate counts every character.
    out_path.write_text(ENTRY, encoding="utf-8", newline="\n")

    # Read-back validation: what landed on disk must be exactly the
    # intended line, valid UTF-8, within the 1-160 character gate.
    written = out_path.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch: entry.txt bytes differ from ENTRY")
    decoded = written.decode("utf-8")  # raises if not valid UTF-8
    if not 1 <= len(decoded) <= 160 or not decoded.strip():
        raise ValueError("read-back entry fails the 1-160 non-whitespace gate")


if __name__ == "__main__":
    main()
