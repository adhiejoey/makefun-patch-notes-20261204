"""make.fun entry runner: Planet Earth v2.0 Patch Notes.

The patch note itself lives in entry.txt, in the same folder as this
script. All this script does is sanity-check it against the bounty
rules — one line, 1-180 characters, real UTF-8 text — and then drop
an identical copy at $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys
from pathlib import Path

CHAR_LIMIT = 180
ENTRY_FILE = "entry.txt"


def fail(msg):
    sys.stderr.write("error: %s\n" % msg)
    return 1


def run():
    folder = Path(__file__).resolve().parent
    source = folder / ENTRY_FILE
    if not source.is_file():
        return fail("entry.txt not found next to main.py (or is not a regular file)")
    data = source.read_bytes()
    try:
        line = data.decode("utf-8")
    except UnicodeDecodeError:
        return fail("entry.txt is not valid UTF-8")
    if not line.strip():
        return fail("entry is blank")
    if line.count("\n") or line.count("\r"):
        return fail("entry must be exactly one line")
    if len(line) > CHAR_LIMIT:
        return fail("entry is %d chars, over the %d-char limit" % (len(line), CHAR_LIMIT))
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / ENTRY_FILE).write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(run())
