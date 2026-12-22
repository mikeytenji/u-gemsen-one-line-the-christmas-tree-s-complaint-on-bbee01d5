import os
import sys

LINE = "You promised the star would be straight by Christmas; I have been leaning left for three weeks to make it look that way."


def validate(text):
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 200):
        return False
    if chr(10) in text or chr(13) in text:
        return False
    for ch in text:
        n = ord(ch)
        if n < 32 or n > 126:
            return False
    if text != text.strip():
        return False
    if "  " in text:
        return False
    if not text[0].isupper():
        return False
    if not text.endswith("."):
        return False
    if text.count(";") != 1:
        return False
    if "Christmas" not in text:
        return False
    return True


def main():
    if not validate(LINE):
        print("invalid entry line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="") as f:
        f.write(LINE)
    print(path)
    print(len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
