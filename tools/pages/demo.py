# The feature demo and the closing CTA banner for the pages build.py writes (styles: assets/feature-demo.css, motion:
# assets/feature-demo.js). After Arrowsterr's home page feature rows: a small label, a headline with its second half
# in gray, a short paragraph, three points, a pill link and one bar per scene on the left; an app window that plays
# the scenes on the right. Each scene is a list of parts that build in one after another; a part's place is --k.
# The copy for each page is in content_demos.py.
import html, math
from ui import ic

STEP = 0.42  # seconds between parts, the same as --fd-step in feature-demo.css
HOLD = 3.4   # seconds a finished scene stays before the next one
P = '/assets/img/people/'
L = '/assets/logos/'
OTTO = '<span class="fd-otto"><svg><use href="#otto"/></svg></span>'


class Scene:
    """One scene: a bar label, the window's breadcrumb and the parts in the order they come in."""
    def __init__(self, label, crumb):
        self.label, self.crumb, self.k, self.parts = label, crumb, 0, []

    def take(self, n=1):
        k = self.k; self.k += n; return k

    def add(self, h):
        self.parts.append(h); return self

    @property
    def dur(self):
        return round(max(6.5, 0.3 + self.k * STEP + HOLD), 2)


def x(k, cls='', tag='div', extra='', style=''):
    return f'<{tag} class="fd-x{" " + cls if cls else ""}" style="--k:{k};{style}"{extra}>'


def face(n, sm=False):
    c = 'fd-av sm' if sm else 'fd-av'
    if n in ('amara', 'diego', 'jordan', 'leo', 'marcus', 'rina', 'sam', 'theo'):
        return f'<img class="{c}" src="{P}{n}.jpg" alt="" width="26" height="26" loading="lazy">'
    return f'<span class="{c}">{n}</span>'


def logo(n):
    ext = 'jpg' if n == 'outlook' else 'png' if n in ('pipedrive', 'attio', 'teams', 'pandadoc') else 'svg'
    return f'<img src="{L}{n}.{ext}" alt="" width="16" height="16" loading="lazy">'


def tag(t, tone=''):
    return f'<span class="fd-tag {tone}">{t}</span>'


def by_otto(t='Otto'):
    return f'<span class="fd-by"><svg><use href="#otto"/></svg>{t}</span>'


# ---------- parts: each takes the scene, adds itself and returns the scene ----------
def ask(s, text, who='rina'):
    w = ' '.join(f'<span style="--i:{i}">{html.escape(t, False)}</span>' for i, t in enumerate(text.split(' ')))
    k = s.take(1 + math.ceil(len(text.split(' ')) * 0.045 / STEP))
    return s.add(f'{x(k, "fd-ask")}<p class="fd-w" style="--k:{k}">{w}</p>{face(who, True)}</div>')


def used(s, n, names=''):
    k = s.take(2)
    t = f'Used {n} tool{"s" if n != 1 else ""}'
    return s.add(f'{x(k, "fd-used", "p")}<span class="fd-spin"></span>{t}{f" <em>{names}</em>" if names else ""}</p>')


def say(s, text, quote=None):
    k = s.take(1)
    q = f'<span class="fd-q">{quote}</span>' if quote else ''
    return s.add(f'{x(k, "fd-say")}{OTTO}<p>{text}{q}</p></div>')


def table(s, cols, rows, head=None, right='', hide=()):
    # cols: names; rows: lists of cells; hide: column numbers to drop on phones
    k = s.take(1)
    h = f'<div class="fd-card-h">{head}<span class="r">{right}</span></div>' if head else ''
    cl = lambda i: ' class="hs"' if i in hide else ''
    th = ''.join(f'<th{cl(i)}>{c}</th>' for i, c in enumerate(cols))
    body = ''
    for r in rows:
        kk = s.take(1)
        body += f'<tr class="fd-x fd-l" style="--k:{kk}">' + ''.join(f'<td{cl(i)}>{c}</td>' for i, c in enumerate(r)) + '</tr>'
    return s.add(f'{x(k, "fd-card")}{h}<table class="fd-tb"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>')


def rows(s, items, head=None, right='', each=True):
    # items: (lead html, title, sub, right html); each=False brings the card in at once
    k = s.take(1)
    h = f'<div class="fd-card-h">{head}<span class="r">{right}</span></div>' if head else ''
    body = ''
    for lead, t, sub, r in items:
        kk = s.take(1) if each else k
        body += f'<div class="fd-row{" fd-x fd-l" if each else ""}"{f" style=\"--k:{kk}\"" if each else ""}>{lead}<span class="t"><b>{t}</b>{f"<small>{sub}</small>" if sub else ""}</span><span class="r">{r}</span></div>'
    return s.add(f'{x(k, "fd-card")}{h}{body}</div>')


def fields(s, head, items, right=''):
    # items: (label, value, source html); each value comes in after the card
    k = s.take(1)
    body = ''
    for lab, v, src in items:
        kk = s.take(1)
        body += f'<div class="fd-field"><span>{lab}</span><b class="fd-x fd-l" style="--k:{kk}">{v}</b>{f"<i class=\"fd-x\" style=\"--k:{kk};font-style:normal\">{src}</i>" if src else ""}</div>'
    return s.add(f'{x(k, "fd-card")}<div class="fd-card-h">{head}<span class="r">{right}</span></div>{body}</div>')


def acts(s, btns, press=False):
    k = s.take(2 if press else 1)
    b = ''.join(f'<span class="{"pri" if i == 0 else ""}{" fd-press" if press and i == 0 else ""}"{f" style=\"--p:{k + 1}\"" if press and i == 0 else ""}>{t}</span>' for i, t in enumerate(btns))
    return s.add(f'{x(k, "fd-acts")}{b}</div>')


def toast(s, text, undo='Undo'):
    k = s.take(1)
    return s.add(f'{x(k, "fd-toast fd-pop")}<span class="ok">{ic("Check", "i12")}</span>{text}{f"<u>{undo}</u>" if undo else ""}</div>')


def flow(s, steps):
    # steps: (icon, title, sub, trigger?)
    k = s.take(0)
    out = ''
    for i, (icon, t, sub, trig) in enumerate(steps):
        kk = s.take(1)
        if i: out += f'<span class="fd-join fd-x" style="--k:{kk}"></span>'
        lead = f'<span class="fd-ic">{icon if icon.startswith("<") else ic(icon, "i14")}</span>'
        out += f'<div class="fd-step fd-x{" fd-trig" if trig else ""}" style="--k:{kk}">{lead}<span class="t"><b>{t}</b><small>{sub}</small></span></div>'
    return s.add(f'<div class="fd-flow">{out}</div>')


def code(s, lines):
    k = s.take(0)
    out = ''.join(f'<span class="fd-x" style="--k:{s.take(1)};display:block">{l or " "}</span>' for l in lines)
    return s.add(f'<pre class="fd-code">{out}</pre>')


def raw(s, h, cls='', n=1, extra=''):
    k = s.take(n)
    return s.add(f'{x(k, cls, extra=extra)}{h}</div>')


def menu(s, items, on=None, head=''):
    k = s.take(1)
    body = ''.join(f'<div class="{"on" if i == on else ""}">{a}{f"<small>{b}</small>" if b else ""}</div>' for i, (a, b) in enumerate(items))
    return s.add(f'{x(k, "fd-menu fd-pop")}{head}{body}</div>')


def bubble(s, text, me=False, when=''):
    k = s.take(1)
    return s.add(f'{x(k, "fd-bub" + (" fd-me" if me else ""))}{text}{f"<small>{when}</small>" if when else ""}</div>')


def ic_box(icon, dark=False):
    inner = icon if icon.startswith('<') else ic(icon, 'i14')
    return f'<span class="fd-ic{" dark" if dark else ""}">{inner}</span>'


# ---------- the module ----------
def demo_html(d, link):
    """d: dict(k, a, b, p, pts=[(icon, text)]*3, scenes=[Scene]); link: (text, href)."""
    sc = d['scenes']
    pts = ''.join(f'<li><i>{ic(i, "i14")}</i>{t}</li>' for i, t in d['pts'])
    bars = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if j == 0 else "false"}" tabindex="{0 if j == 0 else -1}" style="--dur:{s.dur}s"><span>{s.label}</span><i></i></button>' for j, s in enumerate(sc))
    crumbs = ''.join(f'<span class="fd-crumb">{s.crumb}</span>' for s in sc)
    stage = ''.join(f'<div class="fd-sc">{"".join(s.parts)}</div>' for s in sc)
    mark = '<span class="fd-mark"><svg><use href="#mark"/></svg></span>'
    return (f'<section class="fd" data-fd aria-label="{html.escape(d["k"])} demo"><div class="wrap fd-grid">'
            f'<div class="fd-copy"><p class="fd-k">{d["k"]}</p><h2 class="fd-h">{d["a"]} <span>{d["b"]}</span></h2><p class="fd-p">{d["p"]}</p>'
            f'<ul class="fd-pts">{pts}</ul><a class="btn lg fd-more" href="{link[1]}">{link[0]} {ic("ChevronRight", "i14")}</a></div>'
            f'<div class="fd-bars" role="tablist" aria-label="Steps in the demo">{bars}</div>'
            f'<div class="fd-art"><div class="fd-win" aria-hidden="true"><div class="fd-bar"><span class="fd-dots"><i></i><i></i><i></i></span>{mark}<span class="fd-crumbs">{crumbs}</span></div>'
            f'<div class="fd-stage">{stage}</div></div></div>'
            f'</div></section>')


def cta_html(mark_svg, h, p, signup, demo):
    """The closing banner: one headline, one line, Start free and Book a demo."""
    h = ' '.join(h) if isinstance(h, (list, tuple)) else h
    p = (p or '').replace(' Try Sales free for 14 days.', '').strip()
    return (f'<section class="ctab"><div class="wrap"><div class="ctab-in rv">'
            f'<span class="ctab-mark" aria-hidden="true">{mark_svg}</span>'
            f'<h2 class="ctab-h">{h}</h2>' + (f'<p class="ctab-p">{p}</p>' if p else '') +
            f'<div class="ctab-c"><a class="btn btn-white lg" href="{signup}">Start free {ic("ChevronRight", "i14")}</a>'
            f'<a class="btn ctab-ghost lg" href="{demo}">Book a demo</a></div>'
            f'<p class="ctab-s">Try Sales free for 14 days. No card needed.</p></div></div></section>')
