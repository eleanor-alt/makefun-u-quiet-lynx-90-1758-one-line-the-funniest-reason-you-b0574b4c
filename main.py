#!/usr/bin/env python3.13
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one short funny excuse for running late today to
/output/entry.txt. Standard library only, deterministic.
"""

import os

ENTRY = (
    "I'm late because my cat fell asleep across both my shoes, and moving "
    "her would have required a court order and a braver man."
)


def validate(text: str) -> None:
    """Assert the sealed gate's constraints before writing.

    Gate: /output/entry.txt is UTF-8 text of 1-200 characters, not only
    white space. Judge brief: one short, funny, self-contained excuse
    for running late today, landing by the end of a single sentence.
    """
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert text.startswith("I'm late because "), "entry must be a late excuse"
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars -> {out})")


if __name__ == "__main__":
    main()
