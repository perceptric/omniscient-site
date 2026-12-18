# The Prospecting page's own pictures (styles: assets/prospect-art.css, motion: assets/prospect-art.js).
# Three small panels for the cards (lead lists, lookalike companies, buying signals) and one app window per row
# (the search plan, accounts and lookalikes, a job change, emails being found, the Chrome extension, an outreach
# workflow). Each part comes in at its place --k once the picture is in view; transform and opacity only.
# People and companies are sample data. Rules for the words: Otto never writes LinkedIn messages or texts, LinkedIn
# steps go to the rep's To do and the rep sends them by hand, emails and texts come from the team's own templates.
from demo import face, tag, ic_box
from ui import ic

MARK = '<span class="fd-mark"><svg><use href="#mark"/></svg></span>'
CUR = '<i class="pa-cur pa-x" style="--k:{k}"><svg viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.6L10 19z"/></svg></i>'


def x(k, cls='', tag_='div', style=''):
    return f'<{tag_} class="pa-x{" " + cls if cls else ""}" style="--k:{k};{style}">'


def crumb(*parts):
    return '<span>/</span>'.join(f'<b>{p}</b>' if i == len(parts) - 1 else f'<span>{p}</span>' for i, p in enumerate(parts))


def window(kind, crumbs, body, url=None):
    # a light app window in a black panel; url swaps the app bar for a browser bar
    if url:
        bar = f'<div class="fd-bar pa-url"><span class="fd-dots"><i></i><i></i><i></i></span><span class="pa-addr">{ic("Globe", "i12")}{url}</span><span class="pa-ext">{MARK}</span></div>'
    else:
        bar = f'<div class="fd-bar"><span class="fd-dots"><i></i><i></i><i></i></span>{MARK}<span class="pa-crumb">{crumbs}</span></div>'
    return f'<div class="pa pa-{kind}" data-pa aria-hidden="true"><div class="fd-art pa-art"><div class="fd-win">{bar}<div class="pa-body">{body}</div></div></div></div>'


def grade(g):
    return tag(g, 'g' if g == 'A' else 'b' if g == 'B' else 'o')


def btn(t, pri=False, k=None, click=None):
    c = f' pa-click' if click is not None else ''
    cur = CUR.format(k=click) if click is not None else ''
    return f'<span class="pa-btn{" pri" if pri else ""}{c}"{f" style=\"--p:{click + 2.3}\"" if click is not None else ""}>{t}{cur}</span>'


# ---------------------------------------------------------------- the three cards
def card_lists():
    strips = [('amara', 'Amara Okafor', 'amara@palletcloud.com', 'A'), ('diego', 'Diego Ruiz', 'diego.ruiz@verda.io', 'A'),
              ('jordan', 'Jordan Blake', 'jblake@atlascargo.com', 'B'), ('theo', 'Theo Kim', 'theo@northwind.health', 'A')]
    out = f'<div class="pa-prompt pa-x pa-type" style="--k:0"><span class="pa-tw">VPs of sales, fintech, United States</span><i class="pa-caret"></i></div>'
    out += '<div class="pa-deck">' + ''.join(
        f'<div class="pa-strip pa-x pa-deal" style="--k:{4 + i * 1.2};--i:{i}">{face(n, True)}<span class="t"><b>{a}</b><small>{m}</small></span>{grade(g)}</div>'
        for i, (n, a, m, g) in enumerate(strips)) + '</div>'
    out += f'<div class="pa-total pa-x pa-pop" style="--k:10"><b>1,240 leads</b>, 1,096 with a work email</div>'
    return f'<div class="pa pa-fig pa-c1" data-pa aria-hidden="true">{out}</div>'


def card_lookalikes():
    rings = ''.join(f'<i class="pa-ring r{i}"></i>' for i in (1, 2, 3))
    ripple = '<i class="pa-ripple"></i><i class="pa-ripple b"></i>'
    seed = f'<div class="pa-seed pa-x pa-pop" style="--k:0"><span class="pa-logo">H</span><span><b>Harbor &amp; Pine</b><small>Your best customer</small></span></div>'
    # (name, logo letter, x%, y%, ring) closer rings match more
    cos = [('Pallet Cloud', 'P', 60, 20, 1), ('Atlas Cargo', 'A', 80, 35, 1), ('Verda Robotics', 'V', 70, 82, 2),
           ('Northwind Health', 'N', 27, 79, 2), ('Corva', 'C', 15, 50, 3), ('Lumen Freight', 'L', 24, 11, 3)]
    pills = ''.join(f'<span class="pa-co pa-x pa-pop" style="--k:{3 + i};left:{px}%;top:{py}%"><span class="pa-logo sm">{l}</span>{n}</span>'
                    for i, (n, l, px, py, r) in enumerate(cos))
    return f'<div class="pa pa-fig pa-c2" data-pa aria-hidden="true"><div class="pa-orbit">{rings}{ripple}{seed}{pills}</div></div>'


def card_signals():
    ppl = [('rina', 'Job change', 'p'), ('diego', 'New role', 'b'), ('jordan', 'Hiring', 'o')]
    nodes = ''.join(f'<div class="pa-node" style="--i:{i}"><span class="pa-sig pa-x pa-up" style="--k:{2 + i * 2.2}">{tag(t, c)}</span>'
                    f'<span class="pa-halo pa-x pa-ping" style="--k:{1.6 + i * 2.2}"></span>{face(n)}</div>' for i, (n, t, c) in enumerate(ppl))
    return (f'<div class="pa pa-fig pa-c3" data-pa aria-hidden="true"><div class="pa-watch"><i class="pa-track"></i><i class="pa-beam"></i>{nodes}</div>'
            f'<p class="pa-note pa-x" style="--k:9">{ic("Clock", "i12")}Saved leads, checked every two weeks</p></div>')


# ---------------------------------------------------------------- the rows
def row_plan():
    hl = lambda t, k: f'<span class="pa-hl" style="--k:{k}">{t}</span>'
    q = f'Find {hl("heads of sales", 1)} at {hl("fintech", 2)} companies in {hl("the US", 3)} with {hl("50 to 200 people", 4)}, {hl("new in the role", 5)}.'
    ask = f'<div class="pa-ask pa-x" style="--k:0"><p>{q}</p>{face("rina", True)}</div>'
    plan = [('Role', 'Heads and VPs of sales'), ('Industry', 'Fintech'), ('Location', 'United States'), ('Size', '50 to 200 people'), ('Recent move', 'Started in the last year')]
    chips = ''.join(f'<span class="pa-chip pa-x pa-drop" style="--k:{1.6 + i}"><small>{a}</small>{b}</span>' for i, (a, b) in enumerate(plan))
    plan_card = (f'<div class="fd-card pa-x" style="--k:1.2"><div class="fd-card-h"><span class="fd-otto pa-o"><svg><use href="#otto"/></svg></span>Search plan<span class="r">You check it first</span></div>'
                 f'<div class="pa-chips">{chips}</div></div>')
    sample = [('amara', 'Amara Okafor', 'VP Sales, Pallet Cloud', '8 months in role', ''), ('diego', 'Diego Ruiz', 'Head of Sales, Verda Robotics', 'Started in March', ''),
              ('sam', 'Sam Patel', 'VP Revenue, Northwind Health', 'Already in your CRM', 'crm'), ('jordan', 'Jordan Blake', 'Sales Director, Atlas Cargo', 'Hiring 4 sellers', '')]
    tiles = ''.join(f'<div class="pa-tile pa-x pa-pop{" crm" if c else ""}" style="--k:{7.4 + i * .6}">{face(n, True)}<span class="t"><b>{a}</b><small>{s}</small></span>'
                    f'<span class="why">{tag(w) if c else ic("Check", "i12") + w}</span></div>' for i, (n, a, s, w, c) in enumerate(sample))
    samp = f'<div class="pa-samp pa-x" style="--k:7"><p class="pa-lab">8 sample leads, with the reason each one fits</p><div class="pa-tiles">{tiles}</div></div>'
    acts = f'<div class="pa-acts pa-x" style="--k:10.4">{btn("Run the full list", True)}{btn("Change the plan")}</div>'
    return window('plan', crumb('Otto', 'Find leads', 'Plan'), ask + plan_card + samp + acts)


def row_accounts():
    co = (f'<div class="pa-acc pa-x" style="--k:0">{ic_box("Building", True)}<span class="t"><b>Pallet Cloud</b><small>Software, 120 people, Austin</small></span></div>')
    top = ('MC', 'Maya Chen', 'CEO')
    under = [('amara', 'Amara Okafor', 'VP Sales'), ('marcus', 'Marcus Lee', 'Head of RevOps'), ('KO', 'Kofi Owusu', 'CFO')]
    node = lambda f, n, r, k, dm=True: (f'<div class="pa-person pa-x pa-pop" style="--k:{k}">{face(f, True)}<span class="t"><b>{n}</b><small>{r}</small></span></div>')
    tree = (f'<div class="pa-tree"><i class="pa-v pa-x pa-gy" style="--k:1"></i>{node(*top, 1.6)}<i class="pa-v b pa-x pa-gy" style="--k:2.4"></i>'
            f'<i class="pa-h pa-x pa-gx" style="--k:2.8"></i><div class="pa-kids">' +
            ''.join(f'<div class="pa-kid"><i class="pa-v c pa-x pa-gy" style="--k:3.2"></i>{node(f, n, r, 3.6 + i * .6)}</div>' for i, (f, n, r) in enumerate(under)) + '</div></div>')
    left = f'<div class="pa-col"><p class="pa-lab">Decision makers at a company</p>{co}{tree}</div>'
    seed = f'<div class="pa-acc seed pa-x" style="--k:6">{ic_box("Building", True)}<span class="t"><b>Like Pallet Cloud</b><small>Matched on industry, size and location</small></span></div>'
    look = [('Corva', 'Software, 140 people, Dallas', ('Software', '100 to 200', 'Texas')),
            ('Lumen Freight', 'Software, 95 people, Houston', ('Software', '50 to 200', 'Texas')),
            ('Quill Labs', 'Software, 160 people, Austin', ('Software', '100 to 200', 'Austin'))]
    fan = ''.join(f'<div class="pa-like pa-x pa-fan" style="--k:{7 + i * .8};--i:{i}"><span class="pa-logo">{n[0]}</span><span class="t"><b>{n}</b><small>{d}</small>'
                  f'<span class="pa-m">' + ''.join(f'<em class="pa-x pa-pop" style="--k:{7.8 + i * .8 + j * .25}">{ic("Check", "i12")}{m}</em>' for j, m in enumerate(ms)) + '</span></span></div>'
                  for i, (n, d, ms) in enumerate(look))
    right = f'<div class="pa-col"><p class="pa-lab">Companies like your best customers</p>{seed}<div class="pa-fanbox">{fan}</div></div>'
    return window('acct', crumb('Otto', 'Accounts'), f'<div class="pa-two">{left}{right}</div>')


def row_job():
    prof = (f'<div class="pa-prof pa-x" style="--k:0">{face("rina")}<span class="t"><b>Rina Sato</b>'
            f'<span class="pa-flip"><small class="old pa-x pa-leave" style="--k:2.2">Head of Ops, Harbor &amp; Pine</small>'
            f'<small class="new pa-x pa-enter" style="--k:2.6">VP Operations, Pallet Cloud</small></span></span>'
            f'<span class="pa-x pa-pop" style="--k:3.2">{tag("Job change", "p")}</span></div>')
    line = (f'<div class="pa-hist pa-x" style="--k:1"><div class="pa-stop"><i></i><b>Harbor &amp; Pine</b><small>2021 to 2026, bought from you</small></div>'
            f'<span class="pa-run"><i class="pa-x pa-gx" style="--k:3.4"></i></span>'
            f'<div class="pa-stop on pa-x pa-pop" style="--k:4.2"><i></i><b>Pallet Cloud</b><small>Since May</small></div></div>')
    warm = (f'<div class="fd-card pa-x pa-rise2" style="--k:5.4"><div class="fd-row">{ic_box("Building", True)}<span class="t"><b>Pallet Cloud is a warm lead</b>'
            f'<small>Rina bought from you before. Start with her.</small></span><span class="r">{tag("Warm lead", "g")}</span></div>'
            f'<div class="fd-row pa-x pa-l" style="--k:6.2">{ic_box("Briefcase")}<span class="t"><b>Northwind Health is hiring a Head of Sales</b><small>A new role on a saved company</small></span><span class="r">{tag("Hiring", "o")}</span></div>'
            f'<div class="fd-row pa-x pa-l" style="--k:6.8">{ic_box("Globe")}<span class="t"><b>Atlas Cargo filled in your demo form</b><small>Company found from the visit</small></span><span class="r">{tag("Form fill", "b")}</span></div></div>')
    note = f'<p class="pa-note dark pa-x" style="--k:7.8">{ic("Clock", "i12")}Every saved contact is checked for job changes every two weeks</p>'
    return window('job', crumb('People', 'Rina Sato'), prof + line + warm + note)


def row_mail():
    ppl = [('amara', 'Amara Okafor', 'Pallet Cloud', 'amara@palletcloud.com', 'A'), ('diego', 'Diego Ruiz', 'Verda Robotics', 'diego.ruiz@verda.io', 'A'),
           ('jordan', 'Jordan Blake', 'Atlas Cargo', 'jblake@atlascargo.com', 'B'), ('theo', 'Theo Kim', 'Northwind Health', 'theo.kim@northwind.health', 'C'),
           ('marcus', 'Marcus Lee', 'Corva', 'mlee@gmail.com', None)]
    rows = ''
    for i, (n, a, c, m, g) in enumerate(ppl):
        k = 1.4 + i * .9
        if g:
            res = f'<span class="pa-em pa-x pa-enter" style="--k:{k}">{m}</span>'
            gr = f'<span class="pa-x pa-pop" style="--k:{k + .4}">{grade(g)}</span>'
        else:
            res = f'<span class="pa-em pa-x pa-enter strike" style="--k:{k}">{m}</span>'
            gr = f'<span class="pa-x pa-pop" style="--k:{k + .4}">{tag("Dropped", "r")}</span>'
        rows += (f'<div class="pa-mrow{" drop" if not g else ""}" style="--k:{k}">{face(n, True)}<span class="who"><b>{a}</b><small>{c}</small></span>'
                 f'<span class="pa-cell"><i class="pa-skel pa-x pa-leave" style="--k:{k}"></i>{res}</span><span class="pa-gr">{gr}</span></div>')
    tbl = (f'<div class="fd-card pa-x" style="--k:0"><div class="fd-card-h">{ic("Mail", "i14")}Finding work emails<span class="r">Send safety grade</span></div>{rows}</div>')
    why = f'<p class="pa-note dark pa-x" style="--k:6.4">{ic("Ban", "i12")}A personal address that belongs to someone else is dropped</p>'
    fields = [('Industry', 'Software'), ('Size', '120 people'), ('Location', 'Austin, Texas'), ('Website', 'palletcloud.com')]
    f = ''.join(f'<div class="fd-field"><span>{a}</span><b class="pa-x pa-l" style="--k:{7.4 + i * .4}">{b}</b></div>' for i, (a, b) in enumerate(fields))
    co = f'<div class="fd-card pa-x" style="--k:7"><div class="fd-card-h">{ic("Building", "i14")}Pallet Cloud<span class="r">Company details filled in</span></div>{f}</div>'
    return window('mail', crumb('People', 'Work emails'), tbl + why + co)


def row_ext():
    ppl = [('amara', 'Amara Okafor', 'VP Sales'), ('MC', 'Maya Chen', 'CEO'), ('marcus', 'Marcus Lee', 'Head of RevOps'),
           ('KO', 'Kofi Owusu', 'CFO'), ('rina', 'Rina Sato', 'VP Operations'), ('theo', 'Theo Kim', 'Sales Lead')]
    cards = ''.join(f'<div class="pa-pc pa-x" style="--k:{.4 + i * .2}">{face(n)}<b>{a}</b><small>{r}</small><span class="pa-saved pa-x pa-pop" style="--k:{9.6 + i * .15}">{ic("Check", "i12")}Saved</span></div>' for i, (n, a, r) in enumerate(ppl))
    page = f'<div class="pa-site"><p class="pa-sh pa-x" style="--k:0">Meet the Pallet Cloud team</p><div class="pa-pcs">{cards}</div></div>'
    picks = ''.join(f'<div class="pa-pick">{"<span class=\"fd-cb\"><i class=\"pa-x pa-pop\" style=\"--k:" + str(4 + i * .45) + "\">" + ic("Check", "i12") + "</i></span>"}{face(n, True)}<span class="t"><b>{a}</b><small>{r}</small></span></div>' for i, (n, a, r) in enumerate(ppl))
    side = (f'<div class="pa-side pa-x pa-slide" style="--k:2"><div class="pa-side-h">{MARK}<b>6 people on this page</b></div><div class="pa-picks">{picks}</div>'
            f'<div class="pa-acts">{btn("Save 6 people", True, click=6.8)}</div></div>')
    return window('ext', '', f'<div class="pa-browse">{page}{side}</div>', url='palletcloud.com/team')


def row_workflow():
    leads = [('amara', 'Amara Okafor'), ('diego', 'Diego Ruiz'), ('jordan', 'Jordan Blake'), ('theo', 'Theo Kim')]
    lst = ''.join(f'<div class="pa-li pa-x pa-l" style="--k:{.4 + i * .3}">{face(n, True)}<b>{a}</b>{ic("Check", "i12")}</div>' for i, (n, a) in enumerate(leads))
    left = (f'<div class="pa-col"><div class="fd-card pa-x" style="--k:0"><div class="fd-card-h">{ic("Users", "i14")}Saved leads<span class="r">24 people</span></div>{lst}'
            f'<div class="pa-acts in">{btn(ic("Workflow", "i14") + "Add to a workflow", True, click=2)}</div></div>'
            f'<div class="fd-card pa-x pa-rise2 pa-rep" style="--k:11"><div class="fd-card-h">{ic("Chat", "i14")}Replies<span class="r">All owners</span></div>'
            f'<div class="fd-row">{face("amara", True)}<span class="t"><b>Amara Okafor</b><small>"Can we talk Thursday?" by email</small></span><span class="r">{tag("Interested", "g")}</span></div>'
            f'<div class="fd-row pa-x pa-l" style="--k:11.8">{face("diego", True)}<span class="t"><b>Diego Ruiz</b><small>Replied by text</small></span><span class="r">{tag("Meeting booked", "p")}</span></div></div></div>')
    steps = [('Users', 'When leads are added', 'Fintech heads of sales', 'trig', ''),
             ('Mail', 'Send email', 'Template: First touch, from the rep\'s own mailbox', '', ''),
             ('Clock', 'Wait 2 days', 'Stops the moment they reply', '', ''),
             ('<img src="/assets/logos/linkedin.svg" alt="" width="16" height="16">', 'LinkedIn: connect', 'Goes to the rep\'s To do, the rep sends it by hand', '', 'To do'),
             ('Chat', 'Send text', 'Template: Quick check in', '', '')]
    flow = ''
    for i, (icon, t, sub, trig, badge) in enumerate(steps):
        k = 3.6 + i * 1.1
        if i: flow += f'<span class="pa-join pa-x pa-gy" style="--k:{k - .4}"><i class="pa-tok" style="--i:{i}"></i></span>'
        icn = icon if icon.startswith('<') else ic(icon, 'i14')
        b = f'<span class="pa-todo">{tag(badge, "b")}</span>' if badge else ''
        flow += f'<div class="pa-step pa-x pa-pop{" pa-trig" if trig else ""}" style="--k:{k}"><span class="fd-ic">{icn}</span><span class="t"><b>{t}</b><small>{sub}</small></span>{b}</div>'
    right = f'<div class="pa-col"><p class="pa-lab">Fintech first touch</p><div class="pa-flow">{flow}</div></div>'
    return window('wf', crumb('Workflows', 'Fintech first touch'), f'<div class="pa-two wf">{left}{right}</div>')
