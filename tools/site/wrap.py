# Keeps short phrases on one line, so text never breaks in the middle of one ("close more / deals", "a / month").
# build.py runs it on each page: spaces inside a phrase become non-breaking ones in headings, paragraphs, list items and
# questions. The product pictures, code, forms and attributes stay as written. To keep another phrase together, add it to
# PHRASES. Write the pages with ordinary spaces.
import html, re

NB = '\u00a0'
BLOCKS = {'h1': 13, 'h2': 15, 'h3': 19, 'h4': 19, 'p': 26, 'li': 22, 'summary': 22}  # the longest phrase, in letters
LOOSE = 18  # the longest when it's only held by a small word such as "to" or "and"
VOID = {'br', 'img', 'input', 'path', 'use', 'hr', 'rect', 'circle', 'ellipse', 'line', 'source', 'wbr', 'meta', 'link'}
SKIP_TAGS = {'script', 'style', 'svg', 'pre', 'code', 'button', 'form', 'table', 'iframe', 'nav'}
SKIP_CLASS = re.compile(r'(?:^|\s)(?:win|core|v|show|fig|stage|bar|sg|ax-\S+|fd-\S+|x-p|x-s|x-card|x-pane|x-msg|dmo|dm-\S+)(?=\s|$)')

# A word that leans on the next one. Strongest first: when a phrase would get too long, the weaker join gives way.
DET = set('''a an the your our their my its his her every each this these those no any one more most own new next last past
first same full best good real big bad several many few free old current short whole right wrong exact
Google Microsoft Google’s Meta’s verified unlimited missing extra'''.split())
LEAN = set('''to of in on for with from by at as and or but if when who what that than into about is are was be can will
could it’s you we they it so without before after while how where like up over between behind beside'''.split())
PHRASES = [re.compile(r'(?<![\w’-])(?:' + p + r')(?![\w’-])', re.I) for p in (
    r'(?:close|book|find|sell|send|win|add) more \w+',
    r'(?:work|sales|outreach|follow-up|validated|business|customer|starting) emails?',
    r'(?:credit card|CRM updates?|deal updates?|pipeline review|phone number|product (?:docs|sheets|pages)|price list)',
    r'(?:lead lists?|lead ads|lead tool|lead data|contact credits|company details|renewal (?:dates|month)|call notes?)',
    r'(?:action items|key quotes|next steps?|daily limits?|prep briefs?|sales (?:teams?|hire|playbook|reps?|tone))',
    r'(?:decision makers?|AI (?:apps?|models|agents?|assistant)|train AI models)',
    r'(?:Slack alerts?|CSV files?|API keys?|Chrome extension|Chrome Web Store|WhatsApp (?:Business|chats|name)|MCP servers)',
    r'(?:LinkedIn (?:steps?|automation|accounts?)|connection requests?|competitor notes|web address|field change)',
    r'(?:shows?|sync|comes?|came|fills?|filled|goes|go|moves?|turn|turned|signs?|log|typed|stand|stands) (?:up|in|out|over|on|off|between)',
    r'(?:follow each lead|book meetings|team already (?:owns|has)|labell?ed and assigned|booked (?:demo|meeting))',
    r'(?:get in touch|carry on|To do|To do’s|up to date|at a time|(?:at )?any time|out of office|by hand|Limited Use)',
    r'(?:deal moves|days free|warm lead|target list|call ends|someone (?:replies|moves|said)|per seat|per account)',
    r'(?:can’t be verified|hasn’t answered|don’t (?:have|both|get)|give us a URL|asked for|Find mobile|keep the|see the)',
    r'(?:then on|mobile number|external meeting|website form|company size|custom record(?: types?)?|team’s tone|step back)',
    r'(?:(?:press|click) (?:Send|Insert|Connect|Save)|lead arrives|sell to|looking at|look up|write up|add it|suggested it)',
    r'(?:sending pauses|(?:hot|interested) buyers|natural moment|team (?:wrote|approved)|customer said|gets saved|start slowly)',
    r'(?:visible only|tells you|be verified|no single one|always know|sample leads|signed in|working with|who’s coming)',
    r'(?:Microsoft (?:Teams|365|calendar)|Google (?:Meet|Calendar)|Type / (?:and|to)|read-only|years? ago)',
)]


def bind(text, cap, opens, closes, heading=False):
    """Joins the words of each short phrase in one run of text. opens and closes: it starts or ends its block."""
    parts = re.split(r'([ \n]+)', text)
    at = [i for i in range(0, len(parts), 2) if parts[i]]
    words = [html.unescape(parts[i]) for i in at]
    if len(words) < 2:
        return text
    plain = ' '.join(words)
    starts, n = [], 0
    for w in words:
        starts.append(n)
        n += len(w) + 1
    pull = {}
    for i, w in enumerate(words[:-1]):
        if re.search(r'[.,:;?!]$', w):
            continue
        word, begins = w.lower().lstrip('(“'), i == 0 and opens or i and re.search(r'[.?!:]$', words[i - 1])
        if w in DET or word in DET or re.fullmatch(r'\$?[\d,.]+[MK+%]*', w) or w == '>':
            pull[i] = 3
        elif not heading and (begins or word in LEAN or words[i + 1] == '>'):
            pull[i] = 2
    for p in PHRASES:
        for m in p.finditer(plain):
            for i in range(len(words) - 1):
                if m.start() < starts[i + 1] < m.end():
                    pull[i] = 5
    if closes:
        pull[len(words) - 2] = max(4, pull.get(len(words) - 2, 0))
    group = list(range(len(words)))  # the first word of each word's phrase
    joined = set()
    for i in sorted(pull, key=lambda k: (-pull[k], k)):
        lo, hi = group[i], i + 1
        while hi + 1 < len(words) and group[hi + 1] == group[i + 1]:
            hi += 1
        if starts[hi] + len(words[hi]) - starts[lo] <= (cap if pull[i] > 2 else min(cap, LOOSE)):
            for k in range(lo, hi + 1):
                group[k] = lo
            joined.add(i)
    for i in joined:
        parts[at[i] + 1] = '&nbsp;'
    return ''.join(parts)


def keep_phrases(body):
    out, stack = [], []
    tokens = re.findall(r'<!--.*?-->|<[^>]+>|[^<]+', body, re.S)
    for k, t in enumerate(tokens):
        if t.startswith('<!'):
            pass
        elif t.startswith('</'):
            name = t[2:-1].strip().lower()
            while stack and stack.pop()[0] != name:
                pass
        elif t.startswith('<'):
            name = re.match(r'<\s*([\w-]+)', t)[1].lower()
            if name not in VOID and not t.endswith('/>'):
                css = re.search(r'class="([^"]*)"', t)
                skip = name in SKIP_TAGS or 'aria-hidden="true"' in t or bool(css and SKIP_CLASS.search(css[1]))
                stack.append((name, skip or bool(stack and stack[-1][1])))
        elif stack and not stack[-1][1]:
            block = next((n for n, _ in reversed(stack) if n in BLOCKS), None)
            if block:
                before, after = tokens[k - 1], tokens[k + 1] if k + 1 < len(tokens) else ''
                t = bind(t, BLOCKS[block], before.startswith(f'<{block}'), after.startswith(f'</{block}') or after.startswith('<svg'),
                         block[0] == 'h')
        out.append(t)
    return ''.join(out)
