"""Write the Bitcoin price call to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads the entry text shipped beside this program, verifies it against the
kit gate (UTF-8, 1-280 characters, not only whitespace), then writes it to
the output directory. Stdlib only.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as fh:
        text = fh.read()

    stripped = text.strip()
    if not stripped:
        print("entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print("entry is %d characters, over the 280 limit" % len(text),
              file=sys.stderr)
        return 1
    # The judge's first criterion needs a definite price number plus a
    # reason: refuse to write an entry that names no dollar figure or
    # no target moment, so a broken entry.txt can never reach the gate.
    if "$" not in stripped or not any(ch.isdigit() for ch in stripped):
        print("entry names no dollar price number", file=sys.stderr)
        return 1
    if "8 December 2026" not in stripped:
        print("entry names no target moment (8 December 2026)",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)

    # Read-back verification: the written file must match byte for byte.
    with open(out_path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != text:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
