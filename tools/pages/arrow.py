# The shared page parts, after Arrowsterr's home page (styles: assets/arrow.css, motion: assets/arrow.js).
# Every built page and the home page use these, so there is one version of each:
#   tabs_html     the pinned tab section: one framed box, the words on the left and an app window in a black panel on
#                 the right. The section stays pinned while you scroll and each step swaps to the next tab.
#   bento_html    "Everything you need": a head with one highlighted phrase, then white cards with a small real UI each.
#   pricing_html  the plans: Monthly or Yearly, Free, Sales (the dark card), Pro and Enterprise, then the add-ons.
#   faq_html      "Still have questions?" on the left, the answers on the right between hairlines.
#   end_html      the closing panel: grid lines, corner marks, a status bar, the headline, stats, a terminal and a ticker.
# The copy for each page is in content_arrow.py. Scenes come from demo.py (the same parts the old feature demo used).
import html
from ui import ic, LOGOS

SIGNUP = 'https://app.tryomniscient.com/signup'
DEMO = 'mailto:hello@tryomniscient.com?subject=Omniscient%20demo'
MCP_URL = 'https://app.tryomniscient.com/api/mcp'
AR = '<svg class="ax-ar" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV = '<svg class="ax-chev" viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def btn(text, href, kind='line', arrow=True, cls=''):
    """A pill button: dark, line (white with a ring) or light (white on a dark panel) or ghost (on a dark panel)."""
    return f'<a class="ax-btn ax-btn--{kind}{" " + cls if cls else ""}" href="{href}">{text}{AR if arrow else ""}</a>'


def two(a, b):
    """A two-tone headline: the first half in ink, the second in gray."""
    return f'{a} <span class="ax-g">{b}</span>' if b else a


# ---------------------------------------------------------------- the pinned tab section
RAIL = ['Sparkles', 'Building', 'Users', 'Handshake', 'Calendar', 'Mail', 'Workflow', 'Check']
RAIL_FOR = {'Otto': 'Sparkles', 'Companies': 'Building', 'People': 'Users', 'Opportunities': 'Handshake', 'Meetings': 'Calendar',
            'Emails': 'Mail', 'Workflows': 'Workflow', 'Outreach': 'Workflow', 'To do': 'Check', 'Replies': 'Mail'}


def _window(scene):
    first = scene.crumb.split('</')[0].split('>')[-1]
    on = RAIL_FOR.get(first)
    rail = ''.join(f'<span class="{"on" if n == on else ""}">{ic(n, "i14")}</span>' for n in RAIL)
    ws = getattr(scene, 'ws', 'Northwind')  # the workspace name in the window's top bar
    return (f'<div class="axt-win"><div class="axt-rail"><span class="axt-logo"><svg><use href="#mark"/></svg></span>{rail}</div>'
            f'<div class="axt-main"><div class="axt-bar"><span class="axt-ws"><b>{ws[0]}</b>{ws}</span><span class="axt-sl">/</span><span class="axt-cr">{scene.crumb}</span>'
            f'<span class="axt-otto"><svg><use href="#otto"/></svg>Otto</span></div>'
            f'<div class="axt-stage"><div class="fd-sc">{"".join(scene.parts)}</div></div></div></div>')


def tabs_html(tabs, label='What Omniscient does'):
    """tabs: dicts with k (kicker), a, b (the headline's halves), p, pts [(icon, text)] x3, link (text, href), scene."""
    rows = ''
    for i, t in enumerate(tabs):
        pts = ''.join(f'<li><i>{ic(icn, "i14")}</i>{txt}</li>' for icn, txt in t['pts'])
        on = '' if i else ' is-on'
        rows += (f'<div class="axt-row" id="tab-{i + 1}">'
                 f'<div class="axt-copy{on}"><p class="ax-k">{t["k"]}</p><h2 class="axt-h">{two(t["a"], t["b"])}</h2>'
                 f'<p class="axt-p">{t["p"]}</p><ul class="axt-pts">{pts}</ul>'
                 f'{btn(t["link"][0], t["link"][1], "line", cls="axt-more")}</div>'
                 f'<div class="axt-art{on}"><div class="axt-panel" aria-hidden="true">{_window(t["scene"])}</div></div></div>')
    bars = ''.join(f'<button type="button" data-go="{i}"{" aria-current=\"true\"" if i == 0 else ""}><span>{html.escape(t.get("tab") or t["k"], False)}</span><i></i></button>' for i, t in enumerate(tabs))
    return (f'<section class="axt" data-axt style="--n:{len(tabs)}" aria-label="{html.escape(label)}">'
            f'<div class="axt-stick"><div class="wrap"><div class="axt-frame">{rows}'
            f'<div class="axt-prog" aria-label="Tabs">{bars}</div></div></div></div></section>')


# ---------------------------------------------------------------- the industries section
def industries_html(items, title="Powering the world's best GTM teams"):
    """One tab per industry (icon and name) on top of a framed box; the box holds how that kind of business uses
    Omniscient on the left and its scene in a black panel on the right. The last tab is the dark Start free link. Tabs
    switch on click and arrow keys (assets/arrow.js). Shown on every landing page except the /for/ team pages."""
    tabs, panes = '', ''
    for i, t in enumerate(items):
        n = i + 1
        sel = 'true' if i == 0 else 'false'
        tabs += (f'<button type="button" role="tab" class="axi-tab" id="axi-t{n}" aria-controls="axi-p{n}" aria-selected="{sel}"'
                 f'{"" if i == 0 else " tabindex=\"-1\""}><i>{ic(t["icon"], "i14")}</i><span>{t["name"]}</span></button>')
        pts = ''.join(f'<li><i>{ic("Check", "i12")}</i>{x}</li>' for x in t['pts'])
        panes += (f'<div class="axi-pane{" is-on" if i == 0 else ""}" role="tabpanel" id="axi-p{n}" aria-labelledby="axi-t{n}" tabindex="0">'
                  f'<div class="axi-copy"><p class="axi-k"><i></i>Use cases</p><h3 class="axi-h">{t["name"]}</h3>'
                  f'<p class="axi-p">{t["p"]}</p><ul class="axi-pts">{pts}</ul>'
                  f'{btn(t["more"], t["href"], "dark", cls="axi-more")}</div>'
                  f'<div class="axi-art"><div class="axt-panel" aria-hidden="true">{_window(t["scene"])}</div></div></div>')
    go = f'<a class="axi-try" href="{SIGNUP}">Start free<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3.5 4.5 4.5L6 12.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
    return (f'<section class="axi" data-axi aria-labelledby="axi-h"><div class="wrap">'
            f'<div class="axi-head"><h2 class="ax-h2" id="axi-h">{html.escape(title, False)}</h2>'
            f'<p class="ax-lede">Software companies, agencies, law firms, local service businesses, advisors and recruiters each sell in their own way. Pick an industry to see how Omniscient fits yours.</p></div>'
            f'<div class="axi-ui"><div class="axi-row"><div class="axi-tabs" role="tablist" aria-label="Industries">{tabs}</div>{go}</div>'
            f'<div class="axi-box">{panes}</div></div></div></section>')


# ---------------------------------------------------------------- small UIs for the bento cards
def img(name, s=18):
    src = LOGOS[name][0]
    return f'<img class="ax-lg" src="{src}" alt="" width="{s}" height="{s}" loading="lazy">'


def face(n, s=22):
    return f'<img class="ax-face" src="/assets/img/people/{n}.jpg" alt="" width="{s}" height="{s}" loading="lazy">'


def ico(n, dark=False):
    return f'<span class="ax-ico{" dk" if dark else ""}">{ic(n, "i14")}</span>'


def tag(t, tone=''):
    return f'<span class="ax-tag{" " + tone if tone else ""}">{t}</span>'


def ui_list(rows, head=None, right=''):
    """rows: (lead html, name, sub, right html)."""
    h = f'<p class="ax-uh">{head}<span>{right}</span></p>' if head else ''
    body = ''.join(f'<div class="ax-li">{lead}<span class="t"><b>{n}</b>{f"<small>{s}</small>" if s else ""}</span>{r}</div>' for lead, n, s, r in rows)
    return f'<div class="ax-ui ax-list">{h}{body}</div>'


def ui_table(cols, rows, head=None):
    h = f'<p class="ax-uh">{head}</p>' if head else ''
    th = ''.join(f'<th>{c}</th>' for c in cols)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="ax-ui ax-tbl">{h}<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ui_pills(names, extra=''):
    return '<div class="ax-pills">' + ''.join(f'<span class="ax-pill">{img(n)}{n}</span>' for n in names) + extra + '</div>'


def ui_chat(q, a, quote=None, who='sam'):
    qt = f'<span class="ax-quote">{quote}</span>' if quote else ''
    return (f'<div class="ax-ui ax-chat"><div class="ax-q"><span>{q}</span>{face(who, 20)}</div>'
            f'<div class="ax-a"><span class="ax-owl"><svg><use href="#otto"/></svg></span><p>{a}{qt}</p></div></div>')


def ui_fields(head, items, right=''):
    body = ''.join(f'<div class="ax-fd"><span>{k}</span><b>{v}</b>{s}</div>' for k, v, s in items)
    return f'<div class="ax-ui ax-fields"><p class="ax-uh">{head}<span>{right}</span></p>{body}</div>'


def ui_flow(steps):
    out = ''
    for i, (icn, t, s) in enumerate(steps):
        out += (f'<div class="ax-st{" ax-trig" if i == 0 else ""}">{ico(icn, i == 0) if not icn.startswith("<") else f"<span class=\"ax-ico\">{icn}</span>"}'
                f'<span class="t"><b>{t}</b>{f"<small>{s}</small>" if s else ""}</span></div>')
    return f'<div class="ax-flow">{out}</div>'


def ui_stats(items):
    return '<div class="ax-stats">' + ''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in items) + '</div>'


def ui_code(lines):
    return '<pre class="ax-code">' + '\n'.join(lines) + '</pre>'


def ui_lanes(cols):
    out = ''
    for name, color, cards in cols:
        cs = ''.join(f'<div class="ax-card"><b>{t}</b><small>{v}</small></div>' for t, v in cards)
        out += f'<div class="ax-lane"><span><i style="background:{color}"></i>{name}</span>{cs}</div>'
    return f'<div class="ax-lanes">{out}</div>'


def ui_bubbles(items):
    return '<div class="ax-ui ax-bubs">' + ''.join(f'<p class="{"me" if me else ""}">{t}<small>{w}</small></p>' for t, me, w in items) + '</div>'


def ui_menu(items, on=0, head=''):
    h = f'<p class="ax-uh">{head}</p>' if head else ''
    return f'<div class="ax-ui ax-menu">{h}' + ''.join(f'<div class="{"on" if i == on else ""}">{ic(icn, "i14")}{t}<small>{s}</small></div>' for i, (icn, t, s) in enumerate(items)) + '</div>'


def ui_acts(btns):
    return '<div class="ax-acts">' + ''.join(f'<span class="{"pri" if i == 0 else ""}">{b}</span>' for i, b in enumerate(btns)) + '</div>'


def ui_meters(items, head=None):
    h = f'<p class="ax-uh">{head}</p>' if head else ''
    body = ''.join(f'<div class="ax-mt"><span>{lead}{t}</span><b>{v}</b><i style="--to:{p}"></i></div>' for lead, t, v, p in items)
    return f'<div class="ax-ui ax-meters">{h}{body}</div>'


# ---------------------------------------------------------------- the bento
def bento_html(kicker, a, hl, rest, line, cards, ctas=None):
    """cards: (size, a, b, line, ui html); size 'w' spans two thirds. The workspace card is added second."""
    ctas = ctas or [('Book a demo', DEMO, 'line'), ('Start free', SIGNUP, 'dark')]
    work = ('', 'Explore a real', 'Omniscient workspace', 'Connect your inbox and calendar and see your own customers in it the same afternoon. Sales is free for 14 days.',
            ui_list([(img('Gmail'), 'Connect Gmail or Outlook', 'One click, no API keys', tag('1 min', 'g')),
                     (img('Google Calendar'), 'Connect your calendar', 'Briefs before every meeting', tag('1 min', 'g')),
                     (img('HubSpot'), 'Bring your old CRM', 'Duplicates merged for you', tag('Same day'))], 'Your first afternoon')
            + f'<div class="axb-work"><span class="axb-mark"><svg><use href="#mark"/></svg></span>{btn("Start free", SIGNUP, "dark")}</div>')
    cards = list(cards[:1]) + [work] + list(cards[1:])
    out = ''
    for k, (size, ca, cb, cl, ui) in enumerate(cards):
        # rows of six columns: wide + workspace, three small, then the last wide card across the whole row
        cls = ' axb-card--f' if size == 'w' and k == len(cards) - 1 else ' axb-card--w' if size == 'w' else ''
        out += (f'<article class="axb-card{cls}"><h3>{two(ca, cb)}</h3><p>{cl}</p>'
                f'<div class="axb-art" aria-hidden="true">{ui}</div></article>')
    c = ''.join(btn(t, h, k, arrow=False) for t, h, k in ctas)
    return (f'<section class="axb" id="platform"><div class="wrap">'
            f'<div class="axb-head"><p class="ax-k">{kicker}</p><h2 class="ax-h2">{a} <em>{hl}</em>{(" " + rest) if rest else ""}</h2>'
            f'<p class="ax-lede">{line}</p><div class="ax-ctas">{c}</div></div>'
            f'<div class="axb-grid">{out}</div></div></section>')


# ---------------------------------------------------------------- pricing
PLANS = [
    # name, yearly, monthly (None: Free or Enterprise), line, price note, button, href, "Everything in" line,
    # features as (icon, words), popular. Each line is something a buyer would pay for, as the app has it (plans.ts).
    ('Free', 0, None, 'For trying Omniscient with one teammate.', 'Up to 2 people', 'Start for free', SIGNUP, '',
     [('Self-filling CRM', 'Every email, meeting and contact lands on the right record, with no typing.'),
      ('Automation workflows', 'Workflows send email, add LinkedIn steps and update records on their own.'),
      ('Chrome extension', 'Save a profile from any page in one click.'),
      ('500 emails a month', 'Sent from your own Gmail or Microsoft 365 mailbox.'),
      ('10,000 records', 'People and companies together, for up to 2 people.')], False),
    ('Sales', 59, 71, 'Your AI sales team. It finds warm leads and emails them for you.', None, 'Start free trial', SIGNUP, '',
     [('Self-filling CRM', 'Every email, meeting and contact lands on the right record, with no typing.'),
      ('Automation workflows', 'Workflows send email, add LinkedIn steps and update records on their own.'),
      ('Chrome extension', 'Save a profile from any page in one click.'),
      ('10,000 emails a month', 'Sent from your own Gmail or Microsoft 365 mailboxes, with every reply in one inbox.'),
      ('2,000 leads a month', 'Find leads by asking Otto, from 808M people in 249 countries, with verified work emails.'),
      ('2 AI agents', 'Each agent finds new warm leads every day for you to approve.'),
      ('50 mobile numbers a month', 'Mobile numbers for the leads you choose.'),
      ('Meeting notes', 'A brief before each call, then notes and a follow-up draft after it.'),
      ('Ask Otto', 'Ask anything about your deals, with answers quoted from your emails and calls.'),
      ('Visitor identification', 'See which companies visit your website.')], True),
    ('Pro', 199, 239, 'For teams scaling outbound and coaching reps.', None, 'Start free trial', SIGNUP, '',
     [('Self-filling CRM', 'Every email, meeting and contact lands on the right record, with no typing.'),
      ('Automation workflows', 'Workflows send email, add LinkedIn steps and update records on their own.'),
      ('Chrome extension', 'Save a profile from any page in one click.'),
      ('50,000 emails a month', 'Sent from your own Gmail or Microsoft 365 mailboxes, with every reply in one inbox.'),
      ('10,000 leads a month', 'Find leads by asking Otto, from 808M people in 249 countries, with verified work emails.'),
      ('5 AI agents', 'Each agent finds new warm leads every day for you to approve.'),
      ('150 mobile numbers a month', 'Mobile numbers for the leads you choose.'),
      ('Meeting notes', 'A brief before each call, then notes and a follow-up draft after it.'),
      ('Ask Otto', 'Ask anything about your deals, with answers quoted from your emails and calls.'),
      ('Visitor identification', 'See which companies visit your website.'),
      ('Deal reviews', 'MEDDICC filled in from your calls, so you can see what each deal still needs.'),
      ('Manager mode', "See every rep's pipeline and coach them.")], False),
    ('Enterprise', None, None, 'For large teams with custom volume and security.', 'Billed yearly', 'Talk to sales', DEMO, '',
     [('Everything in Pro', None),
      ('Custom volume', 'Agents, leads and emails sized for your team.'),
      ('SSO and audit logs', 'SSO, SCIM and audit logs for your security team.'),
      ('Onboarding', 'Setup and training with our team.')], False),
]

ADDONS = [
    ('Video', 'Call recording', 'A notetaker joins Meet, Zoom and Teams', '+$25 a seat a month'),
    ('UserSearch', 'More emails and contacts', 'Go past your plan\'s monthly limits', 'Priced by volume'),
]


def pricing_html(title='Plans that grow with your team', more=True):
    cards = ''
    for name, y, m, line, note, b, href, inc, feats, pop in PLANS:
        li = ''.join(f'<li>{ic("Check", "i14")}' + (f'<span class="axp-tip" tabindex="0" data-tip="{html.escape(t)}">{n}</span>' if t else f'<span>{n}</span>') + '</li>' for n, t in feats)
        if m:
            price = f'<div class="axp-price"><b data-y="{y}" data-m="{m}">${y}</b><span>per seat a month</span></div><p class="axp-bill" data-y="Billed yearly" data-m="Billed monthly">Billed yearly</p>'
        else:
            price = f'<div class="axp-price"><b>{"$0" if y == 0 else "Custom"}</b></div><p class="axp-bill">{note}</p>'
        cards += (f'<article class="axp-card{" is-pop" if pop else ""}">'
                  f'<div class="axp-top"><h3>{name}</h3>{"<em>Most popular</em>" if pop else ""}</div><p class="axp-d">{line}</p>'
                  f'{price}'
                  f'<a class="ax-btn ax-btn--{"light" if pop else "line"} axp-cta" href="{href}">{b}{AR}</a>'
                  + (f'<p class="axp-inc">{inc}</p>' if inc else '') + f'<ul class="axp-f">{li}</ul></article>')
    adds = ''.join(f'<div class="axp-addon"><span class="ax-ico">{ic(i, "i14")}</span><div><b>{n}</b><span>{d}</span></div><em>{p}</em></div>' for i, n, d, p in ADDONS)
    link = '<a href="/pricing/#compare">Compare every feature, plan by plan' + AR + '</a>' if more else ''
    return (f'<section class="axp" id="pricing"><div class="wrap">'
            f'<div class="axp-head"><h2 class="ax-h2">{title}</h2><p class="ax-lede">Your AI sales team, from $59 a seat. Try Sales free for 14 days, no card needed.</p>'
            f'<div class="axp-cycle" role="group" aria-label="Billing period"><button type="button" data-cycle="m" aria-pressed="false">Monthly</button>'
            f'<button type="button" data-cycle="y" aria-pressed="true">Yearly <span>Save 20%</span></button></div></div>'
            f'<div class="axp-grid">{cards}</div>'
            f'<div class="axp-adds">{adds}</div>'
            f'<p class="axp-fine">Prices are per seat a month. Monthly billing costs 20% more. {link}</p>'
            f'</div></section>')


# ---------------------------------------------------------------- questions
GENERAL_FAQ = [
    ('Does Otto change my records on his own?', 'No. Otto suggests each change with the quote it came from, and you accept or skip it. Every field shows whether you, Otto or a sync set it.'),
    ('How long does setup take?', 'Most teams are running the same afternoon. Connecting Gmail, Outlook, your calendar, Slack or HubSpot is one click each. No API keys.'),
    ('Can I bring my data from HubSpot or Salesforce?', 'Yes. Import from your old CRM or a CSV file. Omniscient finds duplicates and merges them, and you can undo any merge.'),
    ('Does Omniscient send messages on LinkedIn?', 'Never. LinkedIn steps go to the rep\'s To do and the rep sends them by hand. The Chrome extension only saves the page you are on when you click.'),
    ('How does billing work?', 'You pay per seat. Sales is $59 and Pro is $199 a seat a month, billed yearly, and monthly billing costs 20% more. Free stays free for 2 people and 10,000 records.'),
    ('Can I delete or export my data?', 'Yes. Everything you create can be deleted, and any list exports to CSV.'),
]


def faq_html(items, n=7):
    seen = {q for q, _ in items}
    items = list(items) + [x for x in GENERAL_FAQ if x[0] not in seen]
    det = ''.join(f'<details{" open" if k == 0 else ""}><summary>{q}<span class="axf-pm">{CHEV}</span></summary><div class="axf-a"><p>{a}</p></div></details>' for k, (q, a) in enumerate(items[:n]))
    return (f'<section class="axf" id="faq"><div class="wrap axf-grid">'
            f'<div class="axf-side"><h2 class="ax-h2">Still have questions?</h2>'
            f'<p class="ax-lede">We are happy to walk you through it. <a href="{DEMO}">Book a demo</a> and we will show you Omniscient on your own pipeline.</p></div>'
            f'<div class="axf-list">{det}</div></div></section>')


# ---------------------------------------------------------------- the closing panel
TICK = ['808M+ professional profiles', '130M validated work emails', '249 countries', 'Gmail and Outlook', 'Zoom, Google Meet and Teams',
        'WhatsApp Business', 'Slack', 'HubSpot and Salesforce import', 'Claude, ChatGPT and Cursor over MCP', 'REST API and webhooks', 'AI agents in every paid seat']


def end_html(a, b, path, line='Start with a 14-day free trial of Sales. No card needed.', tick=None):
    # The terminal: Claude Code adds Omniscient's MCP server, signs in, then asks a question. The server address is real.
    lines = [
        ('cmd', f'claude mcp add --transport http omniscient {MCP_URL}'),
        ('ok', 'Added MCP server omniscient'),
        ('cmd', 'claude'),
        ('you', '/mcp'),
        ('ok', 'Signed in to Omniscient, workspace Northwind'),
        ('you', 'Which deals over $50k have no next step?'),
        ('dim', 'omniscient: search, list_records, get_record'),
        ('row', 'Harbor &amp; Pine      $126,500   call, 9 days ago'),
        ('row', 'Northwind Health    $84,000    meeting, 3 weeks ago'),
        ('row', 'Verda Robotics      $61,000    email, 12 days ago'),
        ('ok', '3 deals. Want a note with a next step on each?'),
    ]
    mark = {'cmd': '<b>$</b> ', 'you': '<b>&gt;</b> ', 'ok': '<b>&#10003;</b> ', 'row': '<b>&#8250;</b> ', 'dim': ''}
    body = ''.join(f'<p class="axe-l axe-l--{k}" style="--k:{i}">{mark[k]}<span>{t}</span></p>' for i, (k, t) in enumerate(lines))
    body += f'<p class="axe-l axe-l--you" style="--k:{len(lines)}"><b>&gt;</b> <span class="axe-caret"></span></p>'
    tick = ''.join(f'<span>{t}</span>' for t in (tick or TICK)) * 2
    corners = ''.join(f'<i class="axe-c axe-c--{c}" aria-hidden="true"></i>' for c in ('tl', 'tr', 'bl', 'br'))
    return (f'<section class="axe"><div class="wrap"><div class="axe-in" data-axe>{corners}'
            f'<div class="axe-bar" aria-hidden="true"><span><i class="axe-live"></i>Live</span><span>tryomniscient.com{path}</span><span>v2026.12</span></div>'
            f'<div class="axe-grid"><div class="axe-copy"><p class="axe-tag">Ready when you are</p><h2>{a} <span>{b}</span></h2><p class="axe-p">{line}</p>'
            f'<div class="ax-ctas">{btn("Start free", SIGNUP, "light")}{btn("Book a demo", DEMO, "ghost", arrow=False)}</div>'
            f'<dl class="axe-stats"><div><dt>Profiles to search</dt><dd>808M+</dd></div><div><dt>Countries</dt><dd>249</dd></div><div><dt>Free trial of Sales</dt><dd>14 days</dd></div></dl></div>'
            # The right side is a Hairline figure (Settle): crooked tiles that click into a tree. assets/hairline-site.js mounts it.
            f'<div class="axe-stage" data-hl-fig="settle" aria-hidden="true"><i class="axe-orb axe-orb--1"></i><i class="axe-orb axe-orb--2"></i><i class="axe-orb axe-orb--3"></i>'
            f'<i class="axe-glow"></i><div class="axe-fig"></div></div></div>'
            f'<div class="axe-tick" aria-hidden="true"><div>{tick}</div></div></div></div></section>')
