#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the entry line to /output/entry.txt.

The line: buy $25 of flour, sugar and eggs, bake 50 brownies, sell them
at $1.50 each at the office park Monday to Friday ($75 by Friday), with a
fallback if Friday's batch is unsold (cut to $1, move to the school gate).
Stdlib only. Deterministic: two runs produce byte-identical output.
"""

import hashlib
import os
import tempfile

ENTRY = (
    "Buy $25 of flour, sugar and eggs, bake 50 brownies and sell them at "
    "$1.50 each at the office park Monday to Friday \u2014 $75 by Friday. "
    "If Friday's batch is unsold, cut to $1 and move to the school gate."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    data = text.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        # The grader reads entry.txt as another user: 0600 from mkstemp
        # would be unreadable. Make it world-readable before replacing.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print("wrote %s (%d chars, sha256 %s)" % (OUTPUT_PATH, len(text),
                                               hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
