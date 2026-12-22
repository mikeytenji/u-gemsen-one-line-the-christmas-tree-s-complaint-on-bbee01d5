"""One-line entry: the Christmas tree's complaint, revised.

This program stores a single complaint line spoken by a tired tree,
checks that line against every bounty rule before touching the disk,
and then writes it exactly as stored -- no trailing newline -- into
entry.txt inside MAKEFUN_OUTPUT_DIR, or /output when that variable is
unset or empty.

The checks are strict on purpose: a careless edit should fail loudly
here rather than ship a malformed entry. The line must run 1 to 200
characters, stay on one line, use printable ASCII only, carry no
leading, trailing, or doubled spaces, open with a capital letter,
close with its only period, hold exactly one semicolon, name
Christmas, and run between 8 and 40 words.
"""

import os
import sys

LINE = "I leaned left three weeks holding your star straight, ornaments still and lights on all night; Christmas morning, the cat gets breakfast and I get photographed."

MIN_LENGTH = 1
MAX_LENGTH = 200
PRINTABLE_LOW = 32
PRINTABLE_HIGH = 126
REQUIRED_WORD = "Christmas"
REQUIRED_SEMICOLONS = 1
REQUIRED_PERIODS = 1
MIN_WORDS = 8
MAX_WORDS = 40


def collect_errors(text):
    """Return every rule the text breaks, as a list of messages."""
    errors = []
    if not isinstance(text, str):
        errors.append("entry must be a string")
        return errors
    if len(text) < MIN_LENGTH:
        errors.append("entry must not be empty")
    if len(text) > MAX_LENGTH:
        errors.append("entry exceeds 200 characters")
    if chr(10) in text:
        errors.append("entry must be a single line without line feeds")
    if chr(13) in text:
        errors.append("entry must be a single line without carriage returns")
    for ch in text:
        code = ord(ch)
        if code < PRINTABLE_LOW or code > PRINTABLE_HIGH:
            errors.append("entry must use printable ASCII only")
            break
    if text != text.strip():
        errors.append("entry must not start or end with a space")
    if "  " in text:
        errors.append("entry must not contain doubled spaces")
    if text and not text[0].isupper():
        errors.append("entry must start with a capital letter")
    if text and not text.endswith("."):
        errors.append("entry must end with a period")
    if text.count(";") != REQUIRED_SEMICOLONS:
        errors.append("entry must contain exactly one semicolon")
    if " ;" in text or "; " not in text:
        errors.append("semicolon must hug the word before it and take one space after")
    if REQUIRED_WORD not in text:
        errors.append("entry must mention Christmas")
    if text.count(".") != REQUIRED_PERIODS:
        errors.append("entry must be one sentence with exactly one period")
    word_count = len(text.split(" ")) if text else 0
    if word_count < MIN_WORDS or word_count > MAX_WORDS:
        errors.append("entry must contain between 8 and 40 words")
    return errors


def validate(text):
    """Return True only when the text breaks no rule at all."""
    return collect_errors(text) == []


def output_path():
    """Resolve the entry.txt location for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    """Write text to path byte for byte, creating the parent folder."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="ascii", newline="") as handle:
        handle.write(text)


def main():
    """Validate the line, write it out, and report path and length."""
    errors = collect_errors(LINE)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    path = output_path()
    write_entry(path, LINE)
    print(path)
    print(len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
