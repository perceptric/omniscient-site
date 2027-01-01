# Moves blog posts from the old one-seat price to Starter and Growth. Safe to run again.
#   python3 tools/reprice.py            rewrites the lines that repeat from post to post, and the claim logs
#   python3 tools/reprice.py --left     lists the lines about Omniscient that may still state the old offer
#   python3 tools/reprice.py --left slug slug    the same for a few posts
# A pass over new wording needs a person or an agent: this only swaps lines it knows.
import glob, json, os, re, sys

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'blog', '_src')
LOGS = os.path.join(os.path.dirname(os.path.dirname(SRC)), 'docs', 'blog-claims')
CELL = '[From $19 a month for the whole team](/pricing/)'
PRICE = '[From $19 a month](/pricing/) for your whole team, with 1 inbox connected. Growth is $69 with 3 inboxes and LinkedIn, and the AI agent is $20 for each person who uses it'
ALONE = 'with Growth and the AI agent for everyone, one person pays $89 a month, 2 pay $109, 3 pay $129, 4 pay $149, 5 pay $169, 6 pay $189, 7 pay $209, 8 pay $229, 9 pay $249, 10 pay $269, 12 pay $309, 15 pay $369, 20 pay $469 and 25 pay $569'
CLAIM = {
    'id': 'omni-plans-2027',
    'claim': 'Omniscient has two plans, billed monthly, each one price for the whole team with unlimited teammates. Starter is $19 with the CRM, Chrome extension, email automation from 1 inbox and 100 new contacts a month. Growth is $69 with 3 inboxes, 1,000 new contacts a month, LinkedIn automation with 1 sender, website visitors and market signals. The self-updating CRM (Otto, the AI agent) is $20 a month for each person who uses it, with 1,000 AI credits and 2 agents that find leads. 1,000 more contacts are $30 a month, and another LinkedIn sender is $50. It is free to start with the CRM, the extension and 25 contacts and no card; connecting an inbox needs a card and starts a 14-day free trial. A mobile number takes 10 contacts',
    'status': 'supported',
    'evidence': 'https://tryomniscient.com/pricing/ and .claude/skills/omniscient-positioning/SKILL.md (January 1, 2027)',
}
MATH = {'id': 'omni-team-2027', 'claim': 'Omniscient for a team: ' + ALONE, 'status': 'math', 'evidence': '$69 + $20 x people'}

OLD = re.compile(r"\$59|\$71|\$(?:118|177|236|295|354|413|472|531|590|710|885|1,180|1,475)\b|4 cents|\$0\.04|1 cent\b|one cent|(?:300|500|2,500|5,000) (?:verified |new )?(?:contacts|leads)|500 a month|500 per seat|AI credits|one plan|single plan|only plan|same plan|every feature|cheaper plan|free plan|higher starting price|14[ -]days?|each seat|every seat|per seat|a seat\b|paid seat|one seat|seat price|no (?:credit )?card|\$25|\$5 a month|free trial|included in (?:the|every|its)|(?:is|are|all) included|comes? with (?:the|every|each)", re.I)
ABOUT = re.compile(r"omnisc|otto|\(/pricing/\)", re.I)


def split(t):
    """Each line with whether it sits in a section about Omniscient."""
    inside = level = 0
    for l in t.split('\n'):
        h = re.match(r'(#+) ', l)
        if h:
            n = len(h[1])
            if re.search('omniscient', l, re.I):
                inside, level = 1, n
            elif inside and n <= level:
                inside = 0
        yield l, bool(inside)


def line(l, inside):
    own = inside or re.match(r'Omniscient \|', l)
    l = re.sub(r"(main features(?: for teams)?)(?:,)? (?:all |which all |included |with )[^:]*:$", r"\1:", l) if "Omniscient's main features" in l else l
    l = re.sub(r'^- \*\*Verified contacts:\*\* (?:500 a month|500 per seat each month|500 each month)[^*]*$', '- **New contacts:** 1,000 a month on Growth or 100 on Starter, each with a verified work email. Another 1,000 is $30 a month', l)
    l = re.sub(r'^- \*\*(AI agents for leads|Prospecting agents|Lead-finding agents):\*\*.*(?:per seat|each seat|a seat).*$', r'- **\1:** 2 agents that look for new people around the clock, part of the AI add-on', l)
    l = re.sub(r'^- \*\*LinkedIn automation:\*\* (.*?),? with one account (?:included per seat|included for each seat|per seat|in each seat|included with each seat)\.?$', r'- **LinkedIn automation:** \1, with one sender included on Growth', l)
    l = re.sub(r'Try Omniscient free for 14 days(?:, (?:with 300 verified contacts|with no card|no card needed|with every feature|no card required))*\.', 'Start free in Omniscient with the CRM and 25 contacts.', l)
    l = re.sub(r', with 300 verified contacts free in your trial\.', ', and you can start free with 25 contacts.', l)
    if inside:
        l = re.sub(r'^- \*\*No free plan:\*\*.*(?:trial|seat).*$', '- **A small free plan:** It has the CRM, the Chrome extension and 25 contacts. Connecting your inbox needs a paid plan, after 14 free days.', l)
    if re.match(r'Omniscient \| tryomniscient\.com', l):
        l = re.sub(r'\[\$(?:59|71)[^\]]*\]\(/pricing/\)', CELL, l)
        l = re.sub(r'\| \$59(?:/seat/month| a seat a month| per seat a month)?(?:,? billed (?:yearly|annually))?(?= \||$)', '| ' + CELL, l)
    if inside and re.match(r'- \*\*Pric(?:e|ing):\*\*', l) and '$59' in l and 'http' not in l:
        l = '- **' + re.match(r'- \*\*(\w+)', l)[1] + ':** ' + PRICE
    return l


def posts(names):
    for f in sorted(glob.glob(os.path.join(SRC, '*.md'))):
        n = os.path.basename(f)[:-3].lstrip('_')
        if n != 'sample' and (not names or n in names):
            yield n, f


def left(names):
    total = 0
    for n, f in posts(names):
        t = open(f, encoding='utf8').read()
        hits = [(i, l) for i, (l, inside) in enumerate(split(t), 1) if OLD.search(l) and (inside or ABOUT.search(l)) and PRICE not in l and not l.startswith(('- **New contacts:** 1,000 a month on Growth', '- **A small free plan:** It has the CRM')) and not re.search(r'(?:one sender included on Growth|no bot in the call)$', l)]
        hits = [(i, l) for i, l in hits if not (CELL in l and not OLD.search(l.replace(CELL, '')))]
        total += len(hits)
        if hits:
            print(f'\n## {n} ({os.path.relpath(f)})')
            for i, l in hits:
                print(f'{i}: {l}')
    print(f'\n{total} lines')


def log(path):
    raw = open(path, encoding='utf8').read()
    d = json.loads(raw)
    step = re.match(r'\{\n( +)', raw)
    c = d.get('claims')
    if not isinstance(c, list):
        return
    keep = [x for x in c if not (isinstance(x, dict) and re.search(r'omniscient', str(x.get('claim', '')), re.I) and (re.search(r'\$59 (?:a|per) seat|\$71|one plan', str(x.get('claim', ''))) or '$59' in str(x.get('evidence', '')) and x.get('status') == 'math') and not re.search(r'https?://(?!tryomniscient)', str(x.get('evidence', ''))))]
    keep = [x for x in keep if x.get('id') not in (CLAIM['id'], MATH['id'])] + [CLAIM, MATH]
    if keep != c:
        d['claims'] = keep
        with open(path, 'w', encoding='utf8') as f:
            f.write(json.dumps(d, ensure_ascii=False, indent=len(step[1]) if step else 2) + ('\n' if raw.endswith('\n') else ''))


if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if a[0] != '-']
    if '--left' in sys.argv:
        left(names)
        sys.exit()
    changed = 0
    for n, f in posts(names):
        t = open(f, encoding='utf8').read()
        new = '\n'.join(line(l, i) for l, i in split(t))
        if new != t:
            open(f, 'w', encoding='utf8').write(new)
            changed += 1
        p = os.path.join(LOGS, n + '.json')
        if os.path.exists(p) and re.search('omniscient', t, re.I):
            log(p)
    print(changed, 'posts')
