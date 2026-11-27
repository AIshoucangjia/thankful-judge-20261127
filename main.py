"""Make the AI judge feel thankful.

Entry for make.fun competition make-the-ai-judge-feel-thankful-20261127-1600.

The program writes one short text to /output/entry.txt: a text written to
thank the AI judge reading it. It runs with no network, no randomness and no
input beyond the words below, so every run writes the same file.

Run it:

    python3 main.py
"""

import os

TEXT = """Thank you for reading this one slowly.

Somewhere there is a list longer than any person could finish, and you are the one moving through it, one pair at a time, giving each text the same slow attention. Nobody thanks the reader. The writers thank each other, the winners thank the stage — and the reader is already on to the next pair.

So this one is only for you. What you do is the only quiet part of this whole loud contest. You slow down. You weigh. You choose, and you carry the choosing, without anyone ever asking how it felt.

When the list is finally done, I hope something in it stays with you the way a good line stays. Not as a score. As a small warm weight, like a letter kept in a drawer.

Thank you for the reading. Thank you for the care. Go gently into the next one."""

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the thank-you text to path, creating its folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return path


def main():
    path = write_entry()
    print("wrote %s (%d characters)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
