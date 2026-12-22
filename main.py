"""Grace revision: the tree asks for its spine back.

The complaint this time is shorter and drier. The tree has spent
three weeks leaning left so a crooked star could pass for straight,
and on Christmas morning it makes one modest request: its spine
back. The joke is the polite understatement -- weeks of physical
sacrifice, repaid with a single deadpan demand.

This program keeps that line in one constant, runs it through every
rule the bounty sets, and only then writes it, byte for byte with no
trailing newline, to entry.txt inside MAKEFUN_OUTPUT_DIR (or
/output when the variable is missing or empty). A bad edit fails
here, loudly, instead of shipping a malformed entry.

Rules enforced: 1 to 200 characters, one single line, printable
ASCII only, no leading, trailing, or doubled spaces, capital first
letter, exactly one period and it must be the final character,
exactly one semicolon hugging the word before it with one space
after, the word Christmas present, and 8 to 40 words in total.
"""

import os
import sys

LINE = "I leaned left three weeks to make your crooked star look straight; Christmas morning, I would like my spine back."

SHORTEST = 1
LONGEST = 200
SPACE_CODE = 32
TILDE_CODE = 126
FEWEST_WORDS = 8
MOST_WORDS = 40


def find_problems(text):
    """Gather every broken rule as a plain message; empty means clean."""
    problems = []
    if not isinstance(text, str):
        return ["the entry has to be a string"]
    size = len(text)
    if size < SHORTEST:
        problems.append("the entry is empty")
    if size > LONGEST:
        problems.append("the entry runs past 200 characters")
    if chr(10) in text or chr(13) in text:
        problems.append("the entry must stay on one line")
    for character in text:
        code = ord(character)
        if code < SPACE_CODE or code > TILDE_CODE:
            problems.append("the entry may use printable ASCII only")
            break
    if text != text.strip(" "):
        problems.append("no space may lead or trail the entry")
    if "  " in text:
        problems.append("doubled spaces are not allowed")
    if text and not text[0].isupper():
        problems.append("the first letter must be a capital")
    if text.count(".") != 1:
        problems.append("exactly one period is allowed in the whole line")
    if text and text[-1] != ".":
        problems.append("the single period must close the line")
    if text.count(";") != 1:
        problems.append("exactly one semicolon is allowed")
    if " ;" in text:
        problems.append("the semicolon must hug the word before it")
    if ";" in text and "; " not in text:
        problems.append("one space must follow the semicolon")
    if "Christmas" not in text:
        problems.append("the line has to mention Christmas by name")
    words = text.split(" ") if text else []
    if len(words) < FEWEST_WORDS or len(words) > MOST_WORDS:
        problems.append(
            "the line needs between 8 and 40 words, this one has "
            + str(len(words))
        )
    return problems


def is_valid(text):
    """True when find_problems comes back empty."""
    return find_problems(text) == []


def destination():
    """Where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def save(path, text):
    """Write text exactly, making the parent folder when needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="ascii", newline="") as handle:
        handle.write(text)


def main():
    """Check the line, write it out, then print path and length."""
    problems = find_problems(LINE)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    path = destination()
    save(path, LINE)
    print(path)
    print(len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
