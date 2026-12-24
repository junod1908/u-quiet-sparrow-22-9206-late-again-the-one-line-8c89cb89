"""The Kettle Filed a Report — entry for the make.fun bounty "Late Again: The One-Line Excuse Contest".

Writes the entry text to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable (local testing).
"""

import os

TEXT = 'My coffee brewed so slowly the kettle filed a police report before I could even pour it.'
LIMIT = 160


def main() -> None:
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    assert TEXT.strip(), "entry must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    print(TEXT)
    print(f"{len(TEXT)}/{LIMIT} characters")


if __name__ == "__main__":
    main()
