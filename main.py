#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single one-line patch note for Planet Earth v2.0 to
/output/entry.txt, then validates it against the sealed gate:
UTF-8 text, a single line, 1-180 characters, not only whitespace.
"""

import os

ENTRY = (
    "Fixed: the pedestrian crossing button now summons the green man; "
    "previously it was a placebo with a 100% success rate at emotional support."
)


def main() -> None:
    text = ENTRY
    # Gate checks (same rules as the sealed scorer).
    assert text == text.strip() and text, "entry must be non-blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    raw = text.encode("utf-8")
    assert raw.decode("utf-8") == text, "entry must be valid UTF-8"
    assert text.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
