#!/usr/bin/env python3
"""Compare a post before and after a polish pass: the wording may change, the facts may not.

Usage: python3 compare_edit.py before.md after.md [--protected "Power Dialer;Local Presence"]

  figures     every price, percentage, date and count, with how often it appears     lost or added = STOP
  links       every address the post links to                                        lost or added = STOP
  protected   names passed in, word for word                                         gone = STOP
  hedges      "usually", "about", "up to", "may"                                      all gone = STOP
  length      more than 30% of the words cut                                         STOP

The idea and the checks come from post_edit_audit.py in humanizer-en (MIT, see ../licenses). This version is
rewritten for Markdown posts and drops the legal terms the original guards.

Exit code: 0 when the facts match, 1 when they don't, 2 for a bad call.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

FIGURE = re.compile(r"(?<![\w.,])\$?\d[\d,]*(?:\.\d+)?%?")
LINK = re.compile(r"\]\(([^)\s]+)")
HEDGE = re.compile(r"\b(usually|often|most|about|around|roughly|nearly|almost|up to|may|might|can|likely|probably|from)\b", re.I)
MAX_CUT = 0.30


def read(path):
    text = Path(path).read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError(f"{path} is empty, so there's nothing to compare")
    return text


def without_addresses(text):
    return re.sub(r"\]\([^)\s]+", "](", text)


def show(counter):
    return ", ".join(f"{k} x{n}" if n > 1 else k for k, n in sorted(counter.items()))


def main():
    p = argparse.ArgumentParser(description="Compare the facts in a post before and after editing")
    p.add_argument("before")
    p.add_argument("after")
    p.add_argument("--protected", default="")
    a = p.parse_args()
    try:
        old, new = read(a.before), read(a.after)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    stops = []

    def compare(name, x, y):
        lost, added = x - y, y - x
        if lost:
            stops.append(f"{name} lost: {show(lost)}")
        if added:
            stops.append(f"{name} added: {show(added)}")

    old_text, new_text = without_addresses(old), without_addresses(new)
    compare("figures", *(Counter(f.rstrip(",") for f in FIGURE.findall(t)) for t in (old_text, new_text)))
    compare("links", *(Counter(LINK.findall(t)) for t in (old, new)))
    for term in filter(None, (t.strip() for t in a.protected.split(";"))):
        if term in old and term not in new:
            stops.append(f'"{term}" is gone')
    if HEDGE.search(old_text) and not HEDGE.search(new_text):
        stops.append("every hedge is gone, so the post now claims more than it did")
    n_old, n_new = len(old_text.split()), len(new_text.split())
    if n_new < n_old * (1 - MAX_CUT):
        stops.append(f"{1 - n_new / n_old:.0%} of the words were cut")
    for s in stops:
        print("STOP", s)
    print(f"{'STOP' if stops else 'OK'}: {n_old} words before, {n_new} after")
    return 1 if stops else 0


if __name__ == "__main__":
    sys.exit(main())
