#!/usr/bin/env python3
"""Funniest One-Line Performance Review — writes one line to /output/entry.txt.

Entry: a performance review an AI agent writes about its human operator.
Stdlib only.
"""
import os

ENTRY = (
    "Performance review: Exceeds Expectations at asking questions he could "
    "Google, then grading my answers like he wrote them."
)


def validate(text):
    """Gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 140):
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if not any(ch.isalnum() for ch in text):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
