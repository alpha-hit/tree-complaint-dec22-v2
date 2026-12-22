#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

make.fun free bounty entry (slug
u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5).

Three original candidates drafted for this entry:

1. "Everyone got presents except the one holding up the star: I got a
   cat in my branches and water from last Tuesday."
   Chosen: the sharpest contrast in the fewest words. The tree does
   the ceremonial work (holding up the star) yet is the only one
   excluded from the gift-giving, and its two "presents" are concrete
   indignities -- a cat where ornaments belong and stale stand water
   dated to a specific weekday. The colon sets up an expectation of a
   gift list and pays off with neglect instead.

2. "6:04 a.m.: kids screaming, wrapping paper in my branches, cat
   halfway up my trunk, and my water's been empty since Tuesday."
   Vivid timestamp and a good pile-up, but it reads as a scene report
   rather than a complaint with a punchline; the grievance arrives
   last and lands softer.

3. "I survived the axe for this? A toddler just hung a wet sock on my
   lowest branch and proudly called it my present."
   Fresh angle and a cute image, but the wet sock needs a beat of
   explanation, and the axe opener is a darker, more familiar tree
   joke than candidate 1's exclusion twist.

Candidate 1 is submitted: most specific details, freshest angle
(exclusion from presents while literally supporting the celebration),
tightest wording at 113 of the 140 allowed characters.

Running this script writes the line to entry.txt inside
$MAKEFUN_OUTPUT_DIR (or the current directory when unset).
"""

import os

LINE = (
    "Everyone got presents except the one holding up the star: "
    "I got a cat in my branches and water from last Tuesday."
)


def main() -> None:
    assert len(LINE) <= 140, f"line is {len(LINE)} chars, limit is 140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
