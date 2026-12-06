#!/usr/bin/env python3
"""Langton's ant in one line.

A single ant walks a grid of white cells. On white it turns right, flips
the cell black and steps forward; on black it turns left, flips it white
and steps forward. Two trivial rules, 11,000 steps: chaos that resolves
into an endless diagonal highway, printed as a 41x41 field of # and .
"""

import os
from pathlib import Path

ENTRY = r'''print((lambda B:'\n'.join(''.join('#' if (x,y) in B else '.' for x in range(41)) for y in range(41)))(__import__('functools').reduce(lambda s,_:(lambda d:(s[0]^{(s[1],s[2])},s[1]+(0,1,0,-1)[d],s[2]+(-1,0,1,0)[d],d))((s[3]+(-1 if (s[1],s[2]) in s[0] else 1))%4),range(11000),(set(),20,20,0))[0]))'''


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main():
    # The gate allows one text of 1-500 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
