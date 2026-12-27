#!/usr/bin/env python3
"""Check a post's claim log, then find every figure in the post that the log doesn't cover.

Usage: python3 check_claims.py blog/_src/<slug>.md docs/blog-claims/<slug>.json

The log check is adapted from claim-boundary-checker (MIT, see ../licenses). The figure check is ours:
a script can't judge whether a claim is true, but it can spot a price nobody wrote a source for.

Exit code: 0 when everything is covered, 1 when something needs fixing, 2 for a bad call.
"""
import datetime
import json
import re
import sys
from pathlib import Path

STATUSES = {"supported", "math", "example", "unsupported", "uncertain"}
MAX_AGE_DAYS = 31
MAX_AGE_NO_PRICES = 90  # logs with "prices": false, the same limit as tools/blog-publish.mjs

# $1,234.50, 29%, 2,500, 14-day, 0.014
FIGURE = re.compile(r"(?<![\w.,/#-])\$?\d[\d,]*(?:\.\d+)?%?(?!\w|[.,]\d|/\d)")
YEAR = re.compile(r"^20\d\d$")


def figures(text):
    out = set()
    for m in FIGURE.finditer(text):
        f = m.group(0).rstrip(",")
        bare = f.strip("$%").replace(",", "")
        if "." in bare:
            bare = bare.rstrip("0").rstrip(".")
        out.add(("$" if f[0] == "$" else "") + bare + ("%" if f[-1] == "%" else ""))
    return out


def prose(md):
    """The post as a reader sees it: no front matter, link addresses, image paths or list numbers."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = re.sub(r"\]\([^)\s]*(\s+\"([^\"]*)\")?\)", lambda m: "] " + (m.group(2) or ""), md)
    md = re.sub(r"(?m)^\s*(?:#+\s+)?\d+\.\s", "", md)
    return re.sub(r"https?://\S+", "", md)


def check_log(data, today):
    errors = []
    if not str(data.get("evidence_scope") or "").strip():
        errors.append("evidence_scope is empty: say which pages were read")
    try:
        age = (today - datetime.date.fromisoformat(data["checked"])).days
        if age > (MAX_AGE_NO_PRICES if data.get("prices") is False else MAX_AGE_DAYS):
            errors.append(f"checked {age} days ago: read the prices again before publishing")
    except (KeyError, TypeError, ValueError):
        errors.append("checked must be a date like 2026-12-26")
    claims = data.get("claims")
    if not isinstance(claims, list) or not claims:
        return errors + ["claims must be a list with at least one claim"], []
    seen = set()
    for i, c in enumerate(claims):
        if not isinstance(c, dict):
            errors.append(f"claims[{i}] must be an object")
            continue
        name = c.get("id") or f"claims[{i}]"
        if not c.get("id") or c["id"] in seen:
            errors.append(f"{name}: the id must be there and unique")
        seen.add(c.get("id"))
        if not str(c.get("claim") or "").strip():
            errors.append(f"{name}: the claim is empty")
        status = c.get("status")
        if status not in STATUSES:
            errors.append(f"{name}: status must be one of {', '.join(sorted(STATUSES))}")
        elif status in {"unsupported", "uncertain"}:
            errors.append(f"{name}: {status}, so take it out of the post, narrow it or find its source")
        elif not str(c.get("evidence") or "").strip():
            errors.append(f"{name}: {status} needs evidence (a page address, the sum, or why the example has it)")
        elif status == "supported" and not re.search(r"https?://|docs/|\.claude/", c["evidence"]):
            errors.append(f"{name}: supported needs the page it was read on")
    return errors, [c for c in claims if isinstance(c, dict)]


def main(argv):
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        post = Path(argv[1]).read_text(encoding="utf-8")
        data = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"can't read it: {exc}", file=sys.stderr)
        return 2
    errors, claims = check_log(data, datetime.date.today())
    covered = figures(" ".join(f"{c.get('claim', '')} {c.get('evidence', '')}" for c in claims
                               if c.get("status") in {"supported", "math", "example"}))
    text = prose(post)
    missing = []
    for line in text.split("\n"):
        # Single digits and years are counting words ("4 plans", "2027"), unless they carry a $ or a %.
        gap = sorted(f for f in figures(line) if f not in covered and not YEAR.match(f) and not re.fullmatch(r"\d", f))
        if gap:
            missing.append(f"{', '.join(gap)}  in: {line.strip()[:110]}")
    for e in errors:
        print("LOG   ", e)
    for m in missing:
        print("FIGURE", m)
    n = len(figures(text))
    ok = not errors and not missing
    print(f"{'OK' if ok else 'FIX'}: {len(claims)} claims logged, {n} different figures in the post, "
          f"{len(missing)} lines with a figure nobody logged, {len(errors)} log problems")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
