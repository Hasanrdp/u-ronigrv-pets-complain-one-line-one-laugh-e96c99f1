#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry program.

Writes exactly one line, a dog's complaint about its human, to
/output/entry.txt. The line is fixed in this file: no randomness, no
network, no input, so every run produces the same bytes.

The gate requires UTF-8 text of 1 to 140 characters, not only white
space. The program checks the line against its pinned SHA-256 and byte
count before writing, so a changed line fails loudly instead of
silently submitting something else.
"""

import hashlib
import os
import sys

# The entry: one line, in a dog's voice, complaining about its human.
# Chosen by a pre-judge round-robin over six fresh candidates (same
# pairwise brief as the house judge): this line won at a 0.690 mean game
# score, beating the runner-up at 0.550.
ENTRY = "You use a baby voice with me in public and then wonder why the other dogs don't respect me."

# Pinned identity of ENTRY, checked before anything is written.
EXPECTED_SHA256 = "4ff5746bed976806070d7b75c57e507ec8b1f04def45931d85bcb7633da9706c"
EXPECTED_BYTES = 91


def main() -> int:
    text = ENTRY
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} characters, gate needs 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(
            f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} != expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
