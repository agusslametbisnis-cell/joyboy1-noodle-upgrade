#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (max 180 characters) describing the
single best real-world upgrade for a packet of instant noodles to
/output/entry.txt. The upgrade is one clear move: tossing the drained
noodles in sizzling brown butter and a snowfall of parmesan, so the bowl
turns glossy, nutty, and restaurant-rich.
"""

import os

ENTRY = (
    "Toss the drained noodles in sizzling brown butter and a snowfall "
    "of parmesan until every strand turns glossy, nutty, and rich "
    "enough to pass for a restaurant bowl."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
