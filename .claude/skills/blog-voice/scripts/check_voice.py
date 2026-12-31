#!/usr/bin/env python3
"""Flags lines that break the Omniscient writing doc. Usage: check_voice.py <slug> [<slug> ...] or --all"""
import glob, os, re, sys

RULES = [
    ("says we make Omniscient", r"\bwe (also )?(make|made|built|build|sell)\b.{0,60}(omniscient|CRM|one of these|product|tool)|\b(our|my) (own )?(CRM|product|tool|app|AI agent|own)\b|comes from us\b|we're the (maker|team)|\bon our side\b|\b(I'm|we're|I am|we are) .{0,20}biased|keep in mind that we make|(take|read) .{0,30}grain of salt"),
    ("claims independence or testing", r"\b(unbiased|impartial|independent review|no stake)\b|\b(we|I)('ve)? (personally )?(tested|tried|used) (it|this|them|every|each|all)\b"),
    ("first person", r"(?<![\w'])I('m|'d|'ve|'ll)?(?= (?!/O\b)[a-z])"),
    ("says Omniscient has no AI credits", r"\bno AI credits\b|AI (in the price )?without credits|(no|n't have AI) credits to (count|track|think|keep)|not counting AI credits"),
    ("banned word", r"\b(quietly|delve|unlock|leverage|seamless(ly)?|robust|game-changer|supercharge|furthermore|moreover|obviously|let's dive)\b"),
    ("casual filler", r"\b(omg|lol|ka-ching|yikes|ugh|spoiler alert|believe me|trust me|congratulations|a ton of|super easy|okay, |please don't)\b"),
]

def body(text):
    """The post without its frontmatter, code samples, sample emails (quoted lines) and links."""
    text = re.sub(r"\A---\n.*?\n---\n", lambda m: "\n" * m.group().count("\n"), text, flags=re.S)
    return [("" if l.startswith(">") else re.sub(r"\]\([^)]*\)", "]", l)) for l in text.split("\n")]

def check(path):
    text = open(path, encoding="utf-8").read()
    kind = (re.search(r"^type: *(\S+)", text, re.M) or [0, ""])[1]
    out = []
    lines = body(text)
    for n, line in enumerate(lines, 1):
        for name, pattern in RULES:
            m = re.search(pattern, line, re.I if name != "first person" else 0)
            if m:
                out.append(f"  line {n}: {name}: ...{line[max(0, m.start() - 40):m.end() + 40]}...")
    # Pictures (![...]) and spreadsheet references (Deals!F:F) aren't exclamation points.
    if sum(len(re.findall(r"!(?!\[|\$?[A-Z]+\$?\d*[:,)]|\$?[A-Z]+\$?\d)", l)) for l in lines) > 1:
        out.append("  more than one exclamation point")
    joined = "\n".join(lines)
    if kind in ("best-of", "alternatives"):
        for part in re.split(r"^### (?=\d+\. )", joined, flags=re.M)[1:]:
            part = re.split(r"^## ", part, flags=re.M)[0]
            tool = part.split("\n")[0]
            for label, pattern in (("main features", r"main features"), ("Pros", r"^(\*\*Pros\*\*|#+ Pros)$"), ("Cons", r"^(\*\*Cons\*\*|#+ Cons)$"), ("Best for", r"\*\*Best for"), ("Pricing", r"\*\*Pricing")):
                if not re.search(pattern, part, re.M):
                    out.append(f"  {tool}: no {label}")
    if kind == "review":
        for label, pattern in (("main features", r"main features"), ("Pros", r"^#+ Pros$"), ("Cons", r"^#+ Cons$"), ("pricing section", r"^## .*(cost|pric)")):
            if not re.search(pattern, joined, re.M | re.I):
                out.append(f"  no {label}")
    return out

args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
paths = [p for p in sorted(glob.glob("blog/_src/*.md")) if not p.endswith("_sample.md")] if args == ["--all"] else [
    next((p for p in (f"blog/_src/{a}.md", f"blog/_src/_{a}.md") if os.path.exists(p)), None) or sys.exit(f"No post called {a}") for a in args]
bad = 0
for p in paths:
    found = check(p)
    if found:
        bad += 1
        print(p, *found, sep="\n")
print(f"{len(paths) - bad} of {len(paths)} posts pass")
sys.exit(bool(bad))
