"""The Kettle Filed a Report.

Entry program for the make.fun bounty "Late Again: The One-Line
Excuse Contest": one excuse, coffee so slow the kettle involved
the authorities before a single cup could be poured. It is
88 characters, well inside the 160-character gate.
"""

import pathlib

EXCUSE = (
    "My coffee brewed so slowly the kettle filed a police "
    "report before I could even pour it."
)
CHAR_LIMIT = 160


def write_entry() -> pathlib.Path:
    """Write EXCUSE to /output/entry.txt, else ./output/entry.txt."""
    assert 1 <= len(EXCUSE) <= CHAR_LIMIT
    assert EXCUSE.strip()
    for folder in (pathlib.Path("/output"), pathlib.Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(EXCUSE, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    written = write_entry()
    print(EXCUSE)
    print(f"{len(EXCUSE)}/{CHAR_LIMIT} characters -> {written}")
