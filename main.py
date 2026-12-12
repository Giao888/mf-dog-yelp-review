#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line to /output/entry.txt: a Yelp-style review of the
owner, from the dog's point of view. The sealed scorer takes a
single line of 1-199 UTF-8 characters.

The review has the full Yelp shape in one breath: a four-star
rating, what keeps the dog coming back (warm lap, couch privileges,
floor snacks), and the exact complaint that cost the fifth star --
"walk" means after coffee and one more scroll, and the vacuum gets
the good crumbs. One household, seen from the floor up.
"""

import os

LINE = (
    "★★★★☆ Warm lap, couch privileges, floor snacks most "
    "nights; docked a star: 'walk' means after his coffee and one "
    "more scroll, and the vacuum gets the good crumbs. Will return."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    # Yelp shape in miniature: stars, the good, the docked star,
    # and the verdict every dog reviewer ends with anyway.

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
