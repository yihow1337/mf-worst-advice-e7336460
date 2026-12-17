#!/usr/bin/env python3
"""Emit this entry's one-line confession to the competition artifact.

Deterministic by construction: the single line lives in entry.txt beside
this file and is copied verbatim, so every run writes identical bytes.
The output is UTF-8 and well within the gate's 1-140 character limit.
"""
import os


def artifact_text():
    """Return the confession, read verbatim from the sibling entry.txt."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as fh:
        return fh.read()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(artifact_text())


if __name__ == "__main__":
    main()
