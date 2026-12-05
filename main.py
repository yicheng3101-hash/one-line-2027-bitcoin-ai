#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to ``entry.txt`` in the output directory.

Bounty gate (from the published brief):
- exactly one line
- at most 180 characters
- names Bitcoin, AI and 2027
- a bold, falsifiable claim, no hedges

The entry below is 169 characters, inside the 180-character cap.

Output directory: ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
Standard library only. Deterministic: no clock, no randomness, no network.
"""

import os
import sys

LINE = (
    "By Dec 31, 2027, the largest AI cloud will price its compute in "
    "satoshis, not dollars \u2014 and Bitcoin will close the year above "
    "$350,000 as the machines' reserve currency."
)

MAX_CHARS = 180


def main() -> int:
    # Validate the bounty gate before writing anything.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(LINE), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    for required in ("Bitcoin", "AI", "2027"):
        if required not in LINE:
            print("error: entry must mention %s" % required, file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
