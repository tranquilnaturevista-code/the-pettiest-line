#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered - entry program.

Writes one original line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).
The line is fixed and hand-written for this bounty.

The joke: a carrier's own system texts you a cheerful roaming
greeting, then bills you for receiving its own message. The
pettiness is the betrayal itself - the program charges you for
its own words - stated in one tight sentence with a concrete
detail ($12) and the quoted greeting, so the punch lands on the
first read and the line wastes no words.

The program validates it against the competition gate first:
UTF-8 text, 1-140 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "My phone charged me $12 for its own text saying "
    "'Welcome to France!'"
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 140:
        print(
            "gate failure: entry is %d characters, gate needs 1-140"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print(
            "gate failure: entry has leading or trailing whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
