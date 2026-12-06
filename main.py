import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "line.txt")
    with open(source, "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    if not text or "\n" in text or "\r" in text or any(ord(c) < 32 for c in text):
        sys.exit("entry must be a single non-empty line")
    if len(text) > 280:
        sys.exit("entry exceeds 280 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(text)
    print(text)


if __name__ == "__main__":
    main()
