# Builds the home page and every product, solution, team, integration, developer, security and pricing page.
# Sources: tools/site/pages/<path>.html (title and description, a line of ---, then the page), nav.html, footer.html
# and icons.html. Styles and motion: assets/web*.css and assets/web*.js. The clickable app: assets/app-demo.*
# Each page is also written in the languages of i18n.py, from the translations in tools/site/i18n/.
# Run: python3 tools/site/build.py   then: node tools/layout.mjs
import hashlib, html, os, re, sys

import compare
import i18n
from wrap import keep_phrases

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SITE = 'https://tryomniscient.com'
# The extension's Chrome Web Store page. Paste the link here once it's live: the Chrome extension page then says
# "Add to Chrome". While it's empty, the page points to the free trial and the extension's page in the app's Settings.
STORE = ''


def read(*p):
    with open(os.path.join(*p), encoding='utf8') as f:
        return f.read()


def write(text, *p):
    path = os.path.join(*p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf8') as f:
        f.write(text)


def stamp(text):
    """Every link to a file in /assets/ gets ?v=<hash>, so a changed file skips the browser's cache."""
    def one(m):
        v = hashlib.sha1(read(ROOT, 'assets', m[1]).encode()).hexdigest()[:8]
        return f'/assets/{m[1]}?v={v}'
    return re.sub(r'/assets/([\w.-]+\.(?:css|js))(?:\?v=\w+)?(?=["\'])', one, text)


# files that load other files, stamped before the pages that load them
for name in ('web-figures.js', 'web.js', 'app-demo.html'):
    write(stamp(read(ROOT, 'assets', name)), ROOT, 'assets', name)



def installs():
    """The extension page's buttons, and how step 2 says to add it, with or without a store link."""
    arrow = '<svg class="i" aria-hidden="true"><use href="#i-ArrowRight"/></svg>'
    app, demo = 'https://app.tryomniscient.com/signup', 'mailto:hello@tryomniscient.com?subject=Omniscient%20demo'

    def pair(tone):
        if STORE:
            return (f'<a class="b{tone}" href="{STORE}"><img src="/assets/logos/web/chrome.svg" alt="">Add to Chrome</a>'
                    f'<a class="b o" href="{app}">Start free</a>')
        return f'<a class="b{tone}" href="{app}">Start free {arrow}</a><a class="b o" href="{demo}">Book a demo</a>'
    step = (f'Get it from the <a href="{STORE}">Chrome Web Store</a>, then click Connect in Omniscient, under Settings, Chrome extension.' if STORE else
            'In Omniscient, open Settings, then Chrome extension. Download it there, add it to Chrome and click Connect.')
    return {'{{install}}': pair(''), '{{install-night}}': pair(' l'), '{{install-step}}': step}


INSTALLS = installs()
NAV, FOOTER = read(HERE, 'nav.html').strip(), read(HERE, 'footer.html').strip()
ICONS = dict(re.findall(r'(?s)<symbol id="([\w-]+)"(.*?</symbol>)', read(HERE, 'icons.html')))
SCRIPT = read(ROOT, 'assets', 'web.js')
FROM_SCRIPT = {'i-' + n for n in re.findall(r'"([A-Z][A-Za-z0-9]+)"', SCRIPT)}


WORDS = {code: i18n.Words(code) for code in i18n.LANGS}
ONLY_EN = set()  # pages with a line "only: en", which aren't translated
PATHS = set()  # every translated page's path, so translated pages link to each other


def page(path, source, code=''):
    meta, body = source.split('\n---\n', 1)
    meta = dict(line.split(': ', 1) for line in meta.splitlines())
    for k, v in INSTALLS.items():
        body = body.replace(k, v)
    say = WORDS[code] if code else str
    title, text = html.escape(say(meta['title'])), html.escape(say(meta['description']))
    folder = '/'.join(x for x in (code, path) if x)
    url = f'{SITE}/{folder}/' if folder else f'{SITE}/'
    lang = i18n.LANGS[code][0] if code else 'en-US'
    footer = FOOTER.replace('<!--lang-->', '' if path in ONLY_EN else i18n.menu(path, code))
    used = set(re.findall(r'href="#([\w-]+)"', NAV + body + footer)) | FROM_SCRIPT
    icons = ''.join(f'<symbol id="{k}"{v}' for k, v in ICONS.items() if k in used)
    # the open page is marked in the menu
    nav = NAV.replace(f'<a href="/{path}/"', f'<a aria-current="page" href="/{path}/"') if path else NAV
    main, words = keep_phrases(body.strip()) if not code else body.strip(), ''
    if code:
        nav, main, footer = (i18n.links(i18n.translate(x, say), code, PATHS) for x in (nav, main, FOOTER))
        footer = footer.replace('<!--lang-->', i18n.menu(path, code))
        words = f'<script>window.omniWords={say.script()};window.omniLocale="{i18n.LANGS[code][2]}"</script>\n'
    globe = '<script src="/assets/web-globe.js" defer></script>\n' if 'id="horizon"' in body else ''
    globe += '<script src="/assets/web-cosmos.js" defer></script>\n' if 'id="brain"' in body else ''
    globe += '<script type="module" src="/assets/web-ext.js"></script>\n' if 'id="ext"' in body else ''
    globe += '<script src="/assets/web-compare.js" defer></script>\n' if 'class="vm"' in body else ''
    ext = '<link rel="stylesheet" href="/assets/web-ext.css">\n' if 'id="ext"' in body else ''
    return stamp(f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/assets/brand/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/brand/icon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="/assets/brand/apple-icon.png" type="image/png" sizes="180x180">
<meta name="application-name" content="Omniscient">
<meta name="theme-color" content="#ffffff">
<title>{title}</title>
<meta name="description" content="{text}">
<link rel="canonical" href="{url}">
{'' if path in ONLY_EN else i18n.alternates(path, SITE)}<meta property="og:type" content="website">
<meta property="og:site_name" content="Omniscient">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{text}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/brand/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:image" content="{SITE}/assets/brand/og.png">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://app.tryomniscient.com/v.js" data-key="53b2a38db3c0460eb85fb4e0456de30f"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&display=swap">
<link rel="stylesheet" href="/assets/web-scenes.css">
<link rel="stylesheet" href="/assets/web.css">
{ext}</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{icons}</defs></svg>
{nav}
<main id="main">
{main}
</main>
{footer}
{words}<script type="module" src="/assets/web.js"></script>
{globe}<script src="/assets/consent.js" defer></script>
</body>
</html>
''')


pages = {}
for folder, _, files in os.walk(os.path.join(HERE, 'pages')):
    for f in sorted(files):
        path = os.path.relpath(os.path.join(folder, f), os.path.join(HERE, 'pages'))[:-5]
        pages['' if path == 'index' else path] = read(folder, f)
pages.update(compare.pages(pages))
ONLY_EN = {path for path, source in pages.items() if '\nonly: en\n' in source.split('---\n', 1)[0]}
PATHS.update(set(pages) - ONLY_EN)
for path, source in pages.items():
    for code in ('',) if path in ONLY_EN else ('', *i18n.LANGS):
        write(page(path, source, code), ROOT, code, path, 'index.html')
print(f'Built {len(pages)} pages in {len(i18n.LANGS) + 1} languages', file=sys.stderr)
for code, w in WORDS.items():
    if w.missing:
        print(f'{code}: {len(w.missing)} texts have no translation yet and show in English (python3 tools/site/i18n.py {code})', file=sys.stderr)
