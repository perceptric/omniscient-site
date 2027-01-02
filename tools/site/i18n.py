# The landing pages in other languages. build.py writes each page again under /de/, /fr/, /pt/ and /es/.
# A translation file, tools/site/i18n/<code>.json, maps each English text to its translation. Text with no translation
# yet stays in English, and the build says how many there are. Tags inside a text are numbered (<1>...</1>, <2/>), so a
# translation can move them. The product pictures, the sample app, the blog and the legal pages stay in English.
# List what's missing: python3 tools/site/i18n.py de
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = {  # folder: (the page's lang, its name in the menu, how numbers are written)
    'de': ('de', 'Deutsch', 'de-DE'), 'fr': ('fr', 'Français', 'fr-FR'),
    'pt': ('pt-BR', 'Português', 'pt-BR'), 'es': ('es', 'Español', 'es-ES'),
}
VOID = {'br', 'img', 'input', 'path', 'use', 'hr', 'rect', 'circle', 'ellipse', 'line', 'source', 'wbr', 'meta', 'link', 'polyline', 'polygon'}
SKIP_TAGS = {'svg', 'script', 'style', 'pre', 'iframe'}
SKIP_CLASS = re.compile(r'(?:^|\s)(?:win|show|fig|brand|sr-demo)(?=\s|$)')
ATTRS = re.compile(r'(?<=\s)(alt|title|aria-label|placeholder|data-h)="([^"]*[A-Za-z]{2}[^"]*)"')
WORD = re.compile(r'[A-Za-z]{2}')
# text the scripts write (assets/web.js and assets/consent.js)
SCRIPT = [
    'Play motion', 'Pause motion', 'Enter your work email, such as you@company.com.',
    'Email automation from 1 inbox', 'Email automation from 3 inboxes', 'Keep track of your deals and email people',
    'Find new customers by email and LinkedIn', 'For your whole team, billed monthly', '$30 for 1,000 more',
    '$50 for each extra one', '$20 for each person who uses it', 'Included', 'Optional', 'Off', 'Added', 'Add-on',
    '{n} person', '{n} people', '{n} new contacts a month', ', adds ${n} a month',
    'Meeting booked', 'Account sourced', 'Sequence live', 'Call logged', 'Buyer replied', 'Closed won',
    'Cookie choices', 'Cookies', 'Accept', 'Reject', 'Privacy policy',
    'We use cookies to understand how people use this site and to improve it. Storage the site needs to work is always on.',
]


class Node:
    def __init__(self, name, tag, parent):
        self.name, self.tag, self.parent, self.kids, self.end = name, tag, parent, [], ''
        css = re.search(r'class="([^"]*)"', tag)
        self.skip = name in SKIP_TAGS or 'aria-hidden="true"' in tag or bool(css and SKIP_CLASS.search(css[1]))

    def __str__(self):
        return self.tag + ''.join(map(str, self.kids)) + self.end


def parse(text):
    root = at = Node('', '', None)
    for t in re.findall(r'<!--.*?-->|<[^>]+>|[^<]+|<', text, re.S):
        if t.startswith('</'):
            name, n = t[2:-1].strip().lower(), at
            while n and n.name != name:
                n = n.parent
            if n and n.parent:
                n.end, at = t, n.parent
            else:
                at.kids.append(t)
        elif re.match(r'<[a-zA-Z]', t):
            name = re.match(r'<([\w-]+)', t)[1].lower()
            n = Node(name, t, at)
            at.kids.append(n)
            if name not in VOID and not t.endswith('/>'):
                at = n
        else:
            at.kids.append(t)
    return root


def tidy(s):
    return re.sub(r'\s+', ' ', s.replace('&nbsp;', ' ').replace('\u00a0', ' ')).strip()


def translate(text, say):
    """Gives each text of a piece of HTML to say(), and puts back what it returns."""
    def attrs(tag):
        return ATTRS.sub(lambda m: f'{m[1]}="{say(tidy(m[2])).replace(chr(34), "&quot;")}"', tag)

    def numbered(kids, tags):
        out = ''
        for k in kids:
            if isinstance(k, str):
                out += k
                continue
            i = len(tags) + 1
            if k.skip or k.name in VOID or not WORD.search(re.sub(r'<[^>]+>', '', str(k))):
                if not k.skip:
                    k.tag = attrs(k.tag)
                tags.append((str(k), ''))
                out += f'<{i}/>'
            else:
                tags.append((attrs(k.tag), k.end))
                out += f'<{i}>{numbered(k.kids, tags)}</{i}>'
        return out

    def walk(n):
        if n.skip:
            return
        n.tag = attrs(n.tag)
        if not any(isinstance(k, str) and not k.startswith('<!') and WORD.search(html.unescape(k)) for k in n.kids):
            for k in n.kids:
                if not isinstance(k, str):
                    walk(k)
            return
        tags = []
        raw = numbered(n.kids, tags)
        lead = re.match(r'(?:\s|<\d+/>)*', raw)[0]
        tail = re.search(r'(?:\s|<\d+/>)*$', raw[len(lead):])[0]
        mid = raw[len(lead):len(raw) - len(tail)]
        new = lead + say(tidy(mid)) + tail
        new = re.sub(r'<(/?)(\d+)(/?)>', lambda m: tags[int(m[2]) - 1][1 if m[1] else 0], new)
        n.kids = [new]

    root = parse(text)
    walk(root)
    return str(root)


def shape(s):
    return sorted(re.findall(r'</?\d+/?>', s))


class Words:
    """One language's translations. Counts the texts that have none."""
    def __init__(self, code):
        self.code, path = code, os.path.join(HERE, 'i18n', code + '.json')
        self.map = json.load(open(path, encoding='utf8')) if os.path.exists(path) else {}
        self.missing = {}

    def __call__(self, s):
        new = self.map.get(s)
        if new and shape(new) == shape(s):
            return new
        self.missing[s] = 1
        return s

    def script(self):
        # "<" is escaped, so no text can end the script tag
        return json.dumps({s: self(s) for s in SCRIPT}, ensure_ascii=False).replace('<', '\\u003c')


def links(text, code, paths):
    """Links to a page that has a translation go to it, and sign-up and sign-in open the app in the same language. The
    blog and the legal pages stay as they are."""
    text = re.sub(r'(href="https://app\.tryomniscient\.com/sign(?:up|in))"', rf'\1?lang={code}"', text)
    return re.sub(r'href="/((?:[\w-]+/)*)((?:#[\w-]+)?)"', lambda m: f'href="/{code}/{m[1]}{m[2]}"' if m[1].strip('/') in paths else m[0], text)


def alternates(path, site):
    tail = f'{path}/' if path else ''
    rows = [('en', f'{site}/{tail}')] + [(LANGS[c][0], f'{site}/{c}/{tail}') for c in LANGS] + [('x-default', f'{site}/{tail}')]
    return ''.join(f'<link rel="alternate" hreflang="{l}" href="{u}">\n' for l, u in rows)


def menu(path, code=''):
    """The language menu in the footer: the open page in each other language."""
    tail = f'{path}/' if path else ''
    names = {'': ('en', 'English'), **{c: LANGS[c][:2] for c in LANGS}}
    rows = ''.join(f'<a href="/{c + "/" if c else ""}{tail}" lang="{l}" hreflang="{l}">{n}</a>' for c, (l, n) in names.items() if c != code)
    return f'<details class="lang"><summary>{names[code][1]}</summary><div>{rows}</div></details>'


if __name__ == '__main__':
    import build
    w = build.WORDS[sys.argv[1]]
    print(json.dumps(list(w.missing), ensure_ascii=False, indent=0))
