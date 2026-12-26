#!/usr/bin/env python3
"""Check a post against the rules a script can measure. Usage: audit_post.py [slug ...] (no slug: every post)

It counts and compares; it can't tell whether a line is true or interesting, so still read the post.
Exit code 1 when a post has something to fix.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

SRC = Path("blog/_src")
LISTS = {"alternatives", "best-of"}
TEMPLATE = re.compile(
    r"^\W*[\w.\- ]{2,40} is (an?|one of the most) [^.]{0,90}\b(built|designed|made|used|for|alternative|option|choice)\b")
VAGUE = re.compile(r"can feel|may feel|can take time|takes? some (time|setup)|may cost|can cost more|can raise|can add up|^No free plan$", re.I)
STOCK = re.compile(r"A key strength|makes it a (strong|good|natural|relevant|common)|Many teams use it as|one of the most (relevant|established|popular)|a relevant option|specialized tool", re.I)
BANNED = re.compile(
    r"homepage (now|says)|didn't load|not listed|interestingly|thankfully|luckily|fortunately|honestly|notably|quietly"
    r"|\brivals?\b|furthermore|moreover|additionally|in conclusion|\bdelve|\bsimply\b|\bobviously\b|seamless|robust"
    r"|\bleverage|\bunlock|game.changer|supercharge|streamline|empower|—|–", re.I)


def body(md):
    return re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)


def plain(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s).replace("**", "")


def words(s):
    return len(plain(s).split())


def entries(md):
    for part in re.split(r"(?m)^### (?=\d+\. )", md)[1:]:
        part = re.split(r"(?m)^## ", part)[0]
        name, _, rest = part.partition("\n")
        f = {k.lower(): v.strip() for k, v in re.findall(
            r"\*\*(Overview|Pros|Cons|Pricing)\*\*\n(.*?)(?=\n\*\*(?:Overview|Pros|Cons|Pricing)\*\*|\Z)", rest, re.S)}
        yield re.sub(r"^\d+\. ", "", name).strip(), f


def bullets(s):
    return re.findall(r"(?m)^- (.+)$", s or "")


def sentences(md):
    md = re.sub(r"```.*?```", "", body(md), flags=re.S)
    for x in re.split(r"(?<=[.!?])\s+|\n", plain(md)):
        x = x.strip("-* >#")
        if len(x.split()) >= 10 and "|" not in x and "$" not in x:
            yield x


def audit(slug, md, everywhere):
    out = []
    kind = re.search(r"(?m)^type: (\S+)", md).group(1)
    b = body(md)
    if "## Conclusion" in b:
        n = words(b.split("## Conclusion")[1].split("```")[0].split("\n## ")[0])
        if not 75 <= n <= 115:
            out.append(f"conclusion is {n} words (80 to 110)")
    meta = re.search(r'(?m)^meta_description: "(.*)"', md)
    if meta and not 135 <= len(meta.group(1)) <= 162:
        out.append(f"meta description is {len(meta.group(1))} characters (140 to 160)")
    faq = re.search(r"```faq\n(.*?)```", b, re.S)
    if faq:
        for a in re.findall(r"(?m)^A: (.+)$", faq.group(1)):
            if not 35 <= words(a) <= 75:
                out.append(f"FAQ answer is {words(a)} words (40 to 70): {a[:50]}")
    for m in BANNED.finditer(re.sub(r"\]\([^)]*\)", "]", b)):
        out.append(f"banned wording: {m.group(0)!r}")
    if STOCK.search(b):
        out.append(f"stock phrases: {len(STOCK.findall(b))}")
    if kind in LISTS:
        es = list(entries(b))
        named = 0
        for name, f in es:
            ov = plain(f.get("overview", "")).split("```")[0].strip()
            if TEMPLATE.search(ov.split(". ")[0] + "."):
                out.append(f"{name}: template opening: {ov[:70]}")
            if not 60 <= words(ov) <= 140:
                out.append(f"{name}: overview is {words(ov)} words (70 to 130)")
            cons = bullets(f.get("cons"))
            want = 2 if name == "Omniscient" else 3
            if len(cons) != want:
                out.append(f"{name}: {len(cons)} cons (needs {want})")
            for c in cons:
                if VAGUE.search(c) or len(c.split()) < 7:
                    out.append(f"{name}: con without a consequence: {c[:80]}")
                elif len(c.split()) > 30:
                    out.append(f"{name}: con is {len(c.split())} words (up to 25)")
            if len(bullets(f.get("pros"))) != 5:
                out.append(f"{name}: {len(bullets(f.get('pros')))} pros (needs 5)")
            named += any(o != name and re.search(rf"\b{re.escape(o.split(' CRM')[0])}\b", ov) for o, _ in es if o != "Omniscient")
        if es and named * 3 < len(es):
            out.append(f"{named} of {len(es)} overviews compare with another tool by name (a third)")
    for s in sorted(set(sentences(md))):
        n = len(everywhere[s])
        if n > 3 and "Omniscient" not in s and "Otto" not in s and "whole sales motion" not in s:
            out.append(f"same sentence in {n} posts: {s[:90]}")
        elif kind in LISTS and n > 1 and "Omniscient" not in s and "Otto" not in s and "whole sales motion" not in s:
            out.append(f"copied from another post: {s[:90]}")
    return out


def main():
    posts = {p.stem: p.read_text(encoding="utf8") for p in sorted(SRC.glob("*.md")) if not p.stem.startswith("_")}
    everywhere = defaultdict(set)
    for slug, md in posts.items():
        for s in sentences(md):
            everywhere[s].add(slug)
    picked = sys.argv[1:] or list(posts)
    total = 0
    for slug in picked:
        problems = audit(slug, posts[slug], everywhere)
        total += len(problems)
        print(f"{'OK ' if not problems else 'FIX'} {slug}: {len(problems)}")
        if sys.argv[1:]:
            for p in problems:
                print("   ", p)
    print(f"{total} to fix in {len(picked)} posts")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
