"""Lists lines that may still use Omniscient's old prices or limits: python3 tools/old-prices.py <slug> [...] | --all
Looks at the post, its chart spec and its claims file. A match can be another vendor's price, so read each one."""
import glob, os, re, sys

OLD = {39, 59, 129, 47, 71, 155}
NEW = {65, 99, 149, 78, 119, 179}
WORDS = re.compile(r"\b100 (new )?leads (a|per|each) (seat|month)|100 new leads|board[^.|]{0,60}(Pro\b|\$59)|Pro[^.|]{0,40}(adds|starts|plus)[^.|]{0,80}board|(briefs?|prep)[^.|]{0,50}\bPro\b", re.I)

def money(line):
    for m in re.finditer(r"\$([\d,]+(?:\.\d+)?)", line):
        try: yield float(m[1].rstrip(",").replace(",", ""))
        except ValueError: pass

def old(n):
    if n != int(n) or n <= 0: return False
    n = int(n)
    return any(n % p == 0 and n // p <= 120 for p in OLD) or any(n % (p * 12) == 0 for p in OLD)

slugs = [os.path.basename(f)[:-3] for f in sorted(glob.glob("blog/_src/*.md"))] if "--all" in sys.argv else sys.argv[1:]
for slug in slugs:
    if slug.startswith("_"): continue
    for f in (f"blog/_src/{slug}.md", f"tools/charts/{slug}.json", f"docs/blog-claims/{slug}.json"):
        if not os.path.exists(f): continue
        text = open(f).read()
        near = ""
        for i, line in enumerate(text.split("\n"), 1):
            ours = "mniscient" in line or "/pricing/)" in line or "mniscient" in near
            hits = [f"${n:g}" for n in money(line) if old(n)] if ours else []
            if hits or (ours and WORDS.search(line)):
                print(f"{f}:{i}: {' '.join(hits) or 'words'} :: {line.strip()[:230]}")
            near = line
