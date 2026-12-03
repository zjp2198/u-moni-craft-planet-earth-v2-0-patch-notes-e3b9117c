#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - one line.

Writes one patch-note line for Planet Earth v2.0 to /output/entry.txt.
"""

import os

LINE = 'Fixed: the Moon now rises on schedule; previously it slipped 50 minutes later every day and blamed the tides.'

def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-180 characters,
    # not only white space. Fail loudly instead of shipping a bad entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 180 or not text.strip():
        raise SystemExit(f"entry line fails the gate: {len(text)} chars")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if not text.startswith("Fixed:"):
        raise SystemExit("patch-note line must start with 'Fixed:'")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
