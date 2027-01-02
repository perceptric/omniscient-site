# The /compare/<slug>/ pages, built by build.py from compare_data.py. Styles: "compare pages" in assets/web.css.
# The price calculator and the table's button: assets/web-compare.js. These pages are in English only.
import re

from compare_data import C, G, L, M, O, PAGES, PICS, V

APP, DEMO = 'https://app.tryomniscient.com/signup', 'mailto:hello@tryomniscient.com?subject=Omniscient%20demo'
US = ('Omniscient', 'tryomniscient.com')
SAYS = {'+': 'On every paid plan', '~': 'Needs a bigger plan or an add-on', '-': 'Not included'}
KIND = {'+': 'yes', '~': 'part', '-': 'no', '=': 'text'}
MARK = {
    '+': '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="currentColor"/><path d="m4.8 8.2 2.2 2.2 4.2-4.6" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    '~': '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 3.2a4.8 4.8 0 0 1 0 9.6z" fill="currentColor"/></svg>',
    '-': '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 8h8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
}
GROUP_ICON = dict(zip(G, ('UserRoundSearch', 'Mail', 'Video', 'Sparkles', 'ChartColumn', 'ShieldCheck')))


def icon(n):
    return f'<svg class="i" aria-hidden="true"><use href="#i-{n}"/></svg>'


def logo(domain, size):
    return f'<img src="/assets/blog/logos/{domain}.png" alt="" width="{size}" height="{size}">'


def buttons(tone=''):
    return f'<div class="act"><a class="b{tone}" href="{APP}">Start free {icon("ArrowRight")}</a><a class="b o" href="{DEMO}">Book a demo</a></div>'


def picture(name, sources):
    path, n = PICS[name]
    cards = re.findall(r'(?s)<article(?: class="[^"]*")?>\s*(<div class="v".*?)<h3>', sources[path])
    return cards[n].strip()


def table(slug, them):
    def cell(raw, name):
        mark, text = raw[0], raw[2:]
        m = f'<span class="vm-m">{MARK[mark]}<span class="sr">{SAYS[mark]}: </span></span>' if mark in MARK else ''
        return f'<td class="is-{KIND[mark]}" data-h="{name}"><div>{m}<span>{text}</span></div></td>'
    out = ''
    for group, rows in zip(G, M[slug]):
        out += f'<tbody><tr class="vm-g"><th scope="rowgroup" colspan="3"><span>{icon(GROUP_ICON[group])}{group}</span></th></tr>'
        for r in rows:
            label, us, other = r if len(r) == 3 else (L[r[0]], O[r[0]], r[1])
            same = ' data-same' if us[0] == other[0] != '=' else ''
            out += f'<tr{same}><th scope="row">{label}</th>{cell(us, "Omniscient")}{cell(other, them[0])}</tr>\n'
        out += '</tbody>'
    key = ''.join(f'<span class="is-{KIND[m]}"><span class="vm-m">{MARK[m]}</span>{SAYS[m]}</span>' for m in '+~-')
    heads = ''.join(f'<th scope="col"><span>{logo(d, 28)}{n}</span></th>' for n, d in (US, them))
    return (f'<div class="vm"><div class="vm-bar"><p>{key}</p><button type="button" class="vm-diff" aria-pressed="false" hidden>Hide matching rows</button></div>'
            f'<table><thead><tr><th scope="col"><span class="sr">Feature</span></th>{heads}</tr></thead>\n{out}</table></div>')


PARTS = (('base', r'\$([\d,]+) base'), ('each', r'\$([\d,]+) each'), ('agent', r'\$([\d,]+) agent'), ('once', r'\$([\d,]+) once'), ('incl', r'(\d+) included'), ('max', r'up to (\d+)'))
OURS = ('us: Starter | $19 base, $20 agent | 1 connected inbox, 100 new contacts a month, follow-ups and a forecast',
        'us: Growth | $69 base, $20 agent | 3 connected inboxes, 1,000 new contacts a month and LinkedIn steps')


def calculator(slug, them):
    """Plans for a team of five. assets/web-compare.js does the same sum when a slider moves."""
    plans, note, agents = [], '', 'People who use the AI agent'
    for line in (*OURS, *C[slug]):
        k, v = line.split(': ', 1)
        if k == 'note':
            note = v
        elif k == 'agents':
            agents = v
        else:
            name, price, what = v.split(' | ')
            d = {p: int(m[1].replace(',', '')) for p, rx in PARTS if (m := re.search(rx, price))}
            ask = re.search(r'ask (each|team)', price)
            plans.append((k, name, what, d, ask and ask[1]))

    def month(d):
        return d.get('base', 0) + d.get('each', 0) * max(0, 5 - d.get('incl', 0)) + d.get('agent', 0) * 5
    shown = [x for x in plans if not x[4] and x[3].get('max', 5) >= 5]
    top, rows = max(month(x[3]) for x in shown), ''
    for x in plans:
        k, name, what, d, ask = x
        who, on, m = US if k == 'us' else them, x in shown, month(d)
        data = ''.join(f' data-{a}="{b}"' for a, b in d.items()) + (f' data-ask="{ask}"' if ask else '')
        box = f'<label class="vc-ask">{"Price a person each month" if ask == "each" else "Price for the team each month"}<span>$<input type="number" min="0" step="1" inputmode="decimal" placeholder="0"></span></label>' if ask else ''
        price = f'${m:,}' if on else 'Add a price' if ask else f'Up to {d["max"]} {"person" if d["max"] == 1 else "people"}'
        year = f'a month, ${m * 12 + d.get("once", 0):,} in year one' if on else ''
        rows += (f'<li class="is-{k}{"" if on else " is-off"}"{data}><div class="vc-n">{logo(who[1], 28)}<b>{who[0]} {name}</b><small>{what}</small>{box}</div>'
                 f'<p class="vc-p"><b>{price}</b><small>{year}</small></p><i class="vc-b"><i style="width:{max(1, m / top * 100) if on else 0:.1f}%"></i></i></li>\n')

    def slider(key, label, low, high, fill):
        return f'<div class="sl"><p><label for="vc-{key}">{label}</label><output for="vc-{key}">5</output></p><input type="range" id="vc-{key}" data-{key} min="{low}" max="{high}" value="5" style="--f:{fill}%"></div>'
    return (f'<div class="vc"><div class="vc-in" hidden>{slider("people", "People on your team", 1, 30, 13.8)}{slider("agents", agents, 0, 5, 100)}</div>'
            f'<div><p class="vc-for">A team of <b>5</b></p><ul>{rows}</ul></div></div><p class="vs-n">{note}</p>')


def page(slug, sources):
    p = PAGES[slug]
    them, name = (p['name'], p['domain']), p['name']
    jobs = [j.split(' | ') for j in V[slug].split('\n')]

    def panel(who, key, css):
        items = ''.join(f'<li>{icon("Check")}<div><b>{job}</b><p>{why}</p></div></li>' for job, w, why in jobs if w == key)
        return f'<article class="{css}"><h3>{logo(who[1], 36)}Choose {who[0]} for</h3><ul>{items}</ul></article>'
    even = ''.join(f'<p class="vs-n"><b>About even: {job.lower() if job.split()[0] not in ("AI",) else job}.</b> {why}.</p>' for job, w, why in jobs if w == 'even')
    glance = ''.join(f'<div><dt>{a}</dt><dd class="us">{logo(US[1], 22)}<span><span class="sr">Omniscient: </span>{b}</span></dd><dd>{logo(them[1], 22)}<span><span class="sr">{name}: </span>{c}</span></dd></div>' for a, b, c in p['glance'])
    gains = ''.join(f'<article>{picture(pic, sources)}<h3>{h}</h3><p>{t}</p></article>\n' for pic, h, t in p['gains'])
    first = ((f'Connect {name}', f'In Omniscient, open Settings, then Imports, and pick {name}. Sign in and the import begins.'),
             ('Your records come over', 'Companies, people, deals with their stages, and notes arrive together. Duplicates are merged.')) if p['move'] else (
             (f'Export from {name}', f'Download your contacts from {name} as a CSV file, then upload it to Omniscient.'),
             ('Match your columns', 'Say which column is the name, the email and the company. Duplicates are merged.'))
    steps = ''.join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h, t in (*first, ('Connect your inbox', 'Choose how far back to read, up to a year, and your past emails land on the right people and deals.')))
    data = (f'Yes. Omniscient imports your companies, people, deals and notes from {name} in one click. It only reads your {name} data, so you can keep using both while you decide.' if p['move'] else
            f'Yes. Export your contacts from {name} as a CSV file and upload it to Omniscient. Keep a full export of your {name} data as well, because past calls and emails don’t come over in a CSV.')
    better = '; '.join(f'{job[0].lower() + job[1:] if not job.startswith("AI") else job}' for job, w, _ in jobs if w == 'them')
    faq = ((f'Is Omniscient a good {name} alternative?', p['good']), (f'What is {name} better at?', f'{name} is stronger for these jobs: {better}. The table above shows the plan each feature starts on.'),
           ('How much would a team of five pay?', p['cost']), (f'Can I move my data from {name}?', data),
           ('Can I try Omniscient for free?', 'Yes. Start with the CRM, the Chrome extension and 25 contacts, no credit card needed. When you connect an inbox and add a card, a 14-day free trial begins.'))
    faqs = '\n'.join(f'<details{" open" if i == 0 else ""}><summary>{q}{icon("Plus")}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faq))
    price = f'<section id="price"><div class="w"><div class="head"><h2>See the price for your team</h2><p class="lead">Move the sliders to match your team. Omniscient has one price for everyone, and the AI agent is $20 for each person who uses it.</p></div>{calculator(slug, them)}</div></section>\n' if slug in C else ''
    others = ''.join(f'<a href="/compare/{s}/">{logo(o["domain"], 28)}{o["name"]}{icon("ArrowRight")}</a>' for s, o in PAGES.items() if s != slug)
    text = f'''title: Omniscient | {p["title"]}
description: {p["desc"]}
only: en
---
<section class="ph ph-m"><div class="w"><p class="name vh">{logo(US[1], 36)}Omniscient<span>vs</span>{logo(them[1], 36)}{name}</p><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p>{buttons()}</div><div class="stage night"><iframe class="live" src="/assets/app-demo.html#{p["screen"]}" title="Omniscient app. Click around." loading="lazy"></iframe></div></section>
<section class="tight"><div class="w"><dl class="vg">{glance}</dl></div></section>
<section><div class="w"><div class="head"><h2>What you get with Omniscient</h2></div><div class="bento b3">
{gains}</div></div></section>
<section><div class="w"><div class="head"><h2>Which one suits your team?</h2><p class="lead">Both are good at different jobs. Pick the list that sounds like yours.</p></div><div class="vp">{panel(US, "us", "night")}{panel(them, "them", "")}</div>{even}</div></section>
{price}<section id="features"><div class="w"><div class="head"><h2>Every feature, side by side</h2><p class="lead">See what each one includes and the plan it starts on.</p></div>{table(slug, them)}<p class="vs-n">Plans and prices are from each company’s website, as of January 2027. For more detail, read the <a href="/blog/omniscient-vs-{slug}/">full guide to Omniscient and {name}</a>.</p></div></section>
<section><div class="w"><div class="head"><h2>Move over in three steps</h2></div><ol class="vt">{steps}</ol></div></section>
<section><div class="w qs"><h2>Questions you might have</h2><div>
{faqs}</div></div></section>
<section><div class="w"><div class="head"><h2>More comparisons</h2></div><nav class="vo" aria-label="More comparisons">{others}</nav></div></section>
<section class="ca night"><div class="w"><div class="fig" data-fig="globe"></div><h2>Find your next customers today</h2><p class="lead">Start free with the CRM and 25 contacts. No credit card needed.</p>{buttons(" l")}</div></section>
'''
    return re.sub(r"(?<=\w)'(?=\w)|(?<=s)'(?= )", '’', text)


def pages(sources):
    return {f'compare/{slug}': page(slug, sources) for slug in PAGES}
