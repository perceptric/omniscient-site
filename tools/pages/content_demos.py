# The feature demo on each product page (tools/pages/demo.py). Each page gets a label, a headline in two halves, a
# short paragraph, three points and 3 to 5 scenes that play what the product does. Every scene shows a real part of
# the app (checked against the app repo, December 2026); people and companies are sample data.
# Rules for the words: plain and short, Otto never writes LinkedIn messages or contract text, and
# LinkedIn steps are sent by the rep from their To do.
from demo import Scene, ask, used, say, table, rows, fields, acts, toast, flow, code, raw, menu, bubble, face, logo, tag, by_otto, ic_box
from ui import ic

D = {}


def page(slug, k, a, b, p, pts, scenes):
    D[slug] = dict(k=k, a=a, b=b, p=p, pts=pts, scenes=scenes)


def cr(*parts):  # a breadcrumb: the last part is bold
    return '<span>/</span>'.join(f'<b>{x}</b>' if i == len(parts) - 1 else f'<span>{x}</span>' for i, x in enumerate(parts))


def who(n, name):
    return f'<span class="who">{face(n, True)}{name}</span>'


def grade(g):
    return tag(g, 'g' if g == 'A' else 'b' if g == 'B' else 'o')


# ---------------------------------------------------------------- shared scenes
def s_find(q, plan, leads, label='Describe', saved=False):
    s = Scene(label, cr('Otto', 'Find leads'))
    ask(s, q); used(s, 3, 'search plan, people search, CRM check')
    say(s, plan)
    table(s, ['Person', 'Company', 'Why they fit'], leads, hide=(2,))
    acts(s, ['Run the full list', 'Change the plan'])
    return s


def s_save(n_people):
    s = Scene('Save', cr('Otto', 'Find leads', 'Save'))
    rows(s, [
        (face('amara', True), 'Amara Okafor', 'VP Sales, Pallet Cloud', grade('A')),
        (face('diego', True), 'Diego Ruiz', 'Head of Sales, Verda Robotics', grade('A')),
        (face('jordan', True), 'Jordan Blake', 'Sales Director, Atlas Cargo', grade('B')),
        (face('sam', True), 'Sam Patel', 'VP Revenue, Northwind Health', tag('In CRM')),
    ], head='Work emails found', right='Send safety grade')
    acts(s, [f'Save {n_people} people', 'Pick again'], press=True)
    toast(s, f'Saved {n_people} people to People', None)
    return s


def s_signals():
    s = Scene('Signals', cr('People', 'Job changes'))
    rows(s, [
        (face('rina', True), 'Rina Sato moved to Pallet Cloud', 'Was Head of Ops at Harbor &amp; Pine, a customer', tag('Job change', 'p')),
        (ic_box('Building'), 'Verda Robotics is hiring 4 sellers', 'Seen on their careers page this week', tag('Hiring', 'b')),
        (ic_box('Globe'), 'Atlas Cargo filled in your demo form', 'Company found from the visit', tag('Form fill', 'g')),
    ], head='Buying signals', right='This week')
    say(s, 'Rina bought from you before. <b>Pallet Cloud</b> is now a warm lead, and she is the right first person to reach.')
    acts(s, ['Add Rina to a workflow', 'Open Pallet Cloud'])
    return s


def s_ask_table(q, n, names, ans, cols, rws, btns, hide=()):
    s = Scene('Ask', cr('Otto', 'Ask'))
    ask(s, q); used(s, n, names); say(s, ans)
    table(s, cols, rws, hide=hide)
    acts(s, btns)
    return s


def s_change(label, q, line, items, done):
    s = Scene(label, cr('Otto', 'Ask'))
    ask(s, q)
    say(s, line)
    fields(s, f'{ic("Pencil", "i14")}Changes to approve', items, right='You approve first')
    acts(s, ['Approve all', 'Edit'], press=True)
    toast(s, done)
    return s


def s_merge(label='Merge'):
    s = Scene(label, cr('Companies', 'Duplicates'))
    say(s, 'These two look like the same company: the same website and 3 shared people.')
    k = s.take(2); m = s.take(1)
    two = ('<div class="fd-two">'
           '<div class="fd-card"><div class="fd-field"><span>Name</span><b>Pallet Cloud</b></div><div class="fd-field"><span>Website</span><b>palletcloud.com</b></div><div class="fd-field"><span>Emails</span><b>184</b></div></div>'
           '<div class="fd-card"><div class="fd-field"><span>Name</span><b>Pallet Cloud Inc.</b></div><div class="fd-field"><span>Website</span><b>palletcloud.com</b></div><div class="fd-field"><span>Emails</span><b>37</b></div></div>'
           '</div>')
    one = ('<div class="fd-card"><div class="fd-card-h">' + ic('Building', 'i14') + 'Pallet Cloud<span class="r">' + tag('Merged', 'g') + '</span></div>'
           '<div class="fd-field"><span>Website</span><b>palletcloud.com</b></div><div class="fd-field"><span>Emails</span><b>221, all kept</b></div><div class="fd-field"><span>People</span><b>14</b></div></div>')
    s.add(f'<div class="fd-stack"><div class="fd-x fd-go" style="--k:{k};--o:{m}">{two}</div><div class="fd-x fd-pop" style="--k:{m}">{one}</div></div>')
    toast(s, 'Merged 2 companies into Pallet Cloud')
    return s


def s_brief(label='Brief'):
    s = Scene(label, cr('Meetings', 'Pallet Cloud, discovery'))
    raw(s, f'<div class="fd-card-h">{ic("Calendar", "i14")}Today 2:00 PM<span class="r">Brief {by_otto("by Otto")}</span></div>', 'fd-card')
    fields(s, 'Before the call', [
        ('Who', 'Amara Okafor, Diego Ruiz', ''),
        ('Last time', 'Asked about the 400 seat price', ''),
        ('Open question', 'Who signs off on the budget?', ''),
        ('Deal', 'Discovery, $42,000', ''),
    ])
    return s


def s_notes(label='Notes'):
    s = Scene(label, cr('Meetings', 'Pallet Cloud, discovery'))
    rows(s, [(ic_box(logo('zoom')), 'Call ended, 32 minutes', 'Summary, action items and transcript', tag('On the deal', 'g'))], each=False)
    say(s, '<b>Summary.</b> Amara wants to start with 40 seats in March. Legal needs the security pack before they sign.')
    rows(s, [
        (ic_box('Check'), 'Send the security pack', 'Owner: you, by Friday', ''),
        (ic_box('Calendar'), 'Book a call with their CFO', 'Amara will share times', ''),
    ], head='Action items')
    return s


def s_update(label='Update'):
    s = Scene(label, cr('Opportunities', 'Pallet Cloud'))
    say(s, 'From today\'s call, I suggest 3 changes.', '<b>"We want 40 seats live by March."</b> Amara Okafor, today')
    fields(s, f'{ic("Pencil", "i14")}Suggested changes', [
        ('Stage', 'Discovery → Proposal', by_otto()),
        ('Amount', '$42,000 → $57,600', by_otto()),
        ('Next step', 'Send the security pack', by_otto()),
    ])
    acts(s, ['Accept all', 'Edit'], press=True)
    toast(s, 'Pallet Cloud is up to date')
    return s


# ---------------------------------------------------------------- Platform
# Prospecting has its own three scenes: Describe, Save (on a click), Signals.
def lead(n, name, mail, co, g, k):
    return (f'<div class="fd-lead fd-x fd-l" style="--k:{k}">{face(n, True)}<span class="t"><b>{name}</b>'
            f'<small class="fd-x fd-mail" style="--k:{k + .7}">{mail}</small></span><span class="co">{co}</span>'
            f'<span class="fd-x fd-pop g" style="--k:{k + 1.1}">{grade(g)}</span></div>')


def p_describe():
    s = Scene('Describe', cr('Otto', 'Find leads'))
    ask(s, 'Hey Otto, could you find me heads of sales at US fintech companies with 50 to 200 people who started in the role this year?')
    used(s, 3, 'search plan, people search, CRM check')
    say(s, 'My plan: heads and VPs of sales, fintech, United States, 50 to 200 people, started in the last 12 months.')
    k = s.take(1)
    s.add(f'<div class="fd-count fd-x" style="--k:{k}"><span><b>1,240 people</b> match</span><span class="r">1,096 with a work email</span>'
          f'<div class="fd-meter" style="--k:{k}"><i style="--to:.88"></i></div></div>')
    k = s.take(1)
    rws = [('amara', 'Amara Okafor', 'amara@palletcloud.com', 'Pallet Cloud', 'A'),
           ('diego', 'Diego Ruiz', 'diego.ruiz@verda.io', 'Verda Robotics', 'A'),
           ('jordan', 'Jordan Blake', 'jblake@atlascargo.com', 'Atlas Cargo', 'B'),
           ('theo', 'Theo Kim', 'theo@northwind.health', 'Northwind Health', 'A')]
    body = ''.join(lead(n, a, m, c, g, s.take(1)) for n, a, m, c, g in rws)
    s.add(f'<div class="fd-card fd-x" style="--k:{k}"><div class="fd-card-h">{ic("Radar", "i14")}Leads<span class="r">Send safety grade, A to F</span></div>{body}</div>')
    acts(s, ['Pick leads to save', 'Change the plan'])
    return s


def p_save():
    s = Scene('Save', cr('Otto', 'Find leads', 'Save'))
    say(s, 'Pick the leads you want. I save them only when you click.')
    k = s.take(1)
    rws = [('amara', 'Amara Okafor', 'VP Sales, Pallet Cloud', True), ('diego', 'Diego Ruiz', 'Head of Sales, Verda Robotics', True),
           ('sam', 'Sam Patel', 'VP Revenue, Northwind Health', None), ('jordan', 'Jordan Blake', 'Sales Director, Atlas Cargo', True)]
    body = ''
    for n, a, sub, pick in rws:
        if pick:
            kk = s.take(1)
            cb = f'<span class="fd-cb"><i class="fd-x fd-pop" style="--k:{kk}">{ic("Check", "i12")}</i></span>'
            r = grade('A' if n != 'jordan' else 'B')
        else:
            cb = '<span class="fd-cb off"></span>'
            r = tag('Already in your CRM')
        body += f'<div class="fd-row">{cb}{face(n, True)}<span class="t"><b>{a}</b><small>{sub}</small></span><span class="r">{r}</span></div>'
    s.add(f'<div class="fd-card fd-x" style="--k:{k}"><div class="fd-card-h">{ic("Users", "i14")}Pick who to save<span class="r">3 picked</span></div>{body}</div>')
    k = s.take(3)
    cur = '<svg viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.6L10 19z"/></svg>'
    s.add(f'<div class="fd-acts fd-x" style="--k:{k}"><span class="pri fd-press fd-click" style="--p:{k + 2.4}">{ic("Check", "i14")}Save 3 people'
          f'<i class="fd-cur" style="--k:{k}">{cur}</i></span><span>Cancel</span></div>')
    k = s.take(1); s.take(1)
    s.add(f'<div class="fd-card fd-x fd-pop" style="--k:{k}">'
          f'<div class="fd-row fd-x fd-l" style="--k:{k + .5}">{ic_box("Users")}<span class="t"><b>3 people added to People</b><small>Work emails filled in, each graded A to F</small></span><span class="r">{tag("New", "g")}</span></div>'
          f'<div class="fd-row fd-x fd-l" style="--k:{k + 1}">{ic_box("Building")}<span class="t"><b>3 companies added to Companies</b><small>Industry, size and location filled in</small></span><span class="r">{tag("New", "g")}</span></div></div>')
    toast(s, 'Saved 3 people and 3 companies')
    return s


def p_signals():
    s = Scene('Signals', cr('People', 'Signals'))
    k = s.take(1)
    items = [(face('rina', True), 'Rina Sato moved to Pallet Cloud', 'Was Head of Ops at Harbor &amp; Pine, a customer', tag('Job change', 'p'), '2h'),
             (face('diego', True), 'Diego Ruiz is now VP Sales', 'Promoted at Verda Robotics', tag('New role', 'b'), '5h'),
             (ic_box('Building'), 'Atlas Cargo is hiring 4 sellers', 'Account executives in Austin and Denver', tag('Hiring', 'o'), '1d'),
             (face('leo', True), 'Leo Brandt joined Northwind Health', 'Head of Marketing, was at Corva', tag('Job change', 'p'), '2d')]
    body = ''
    for lead_, t, sub, tg, when in items:
        kk = s.take(1)
        body += f'<div class="fd-feed fd-x fd-drop" style="--k:{kk}">{lead_}<span class="t"><b>{t}</b><small>{sub}</small></span><span class="r">{tg}<small>{when}</small></span></div>'
    s.add(f'<div class="fd-card fd-x" style="--k:{k}"><div class="fd-card-h"><span class="fd-live"></span>Signals on saved leads<span class="r">Checked every two weeks</span></div><div class="fd-feedb">{body}</div></div>')
    say(s, 'Rina bought from you at Harbor &amp; Pine. <b>Pallet Cloud</b> is now a warm lead, and she is the right first person to reach.')
    acts(s, ['Add Rina to a workflow', 'Open Pallet Cloud'])
    return s


page('product/prospecting', 'Prospecting', 'Describe your buyer.', 'Get the list with work emails.',
     'Tell Otto who you want to reach. He shows his plan and a sample, builds the full list with work emails, and saves the leads you pick to your CRM.',
     [('Radar', 'Plain words, no filters to learn'), ('Mail', 'Work emails with a send safety grade'), ('Bell', 'Job changes and hiring on every lead')],
     [p_describe(), p_save(), p_signals()])

page('product/find-leads', 'Find leads', 'Ask for your buyers.', 'Otto brings back the list.',
     'Say the role, industry, size or place in your own words. Otto finds the people who fit and marks the ones already in your CRM.',
     [('SearchIcon', 'Search by role, industry, size and place'), ('Building', 'Find more companies like your best ones'), ('Users', 'People already in your CRM are marked')],
     [s_find('Hey Otto, could you find me marketing leaders at software companies in Berlin with 20 to 100 people?',
             'My plan: heads and VPs of marketing, software, Berlin, 20 to 100 people. <b>8 sample leads</b> first:',
             [[who('leo', 'Leo Brandt'), 'Northwind Health', 'Head of Marketing'],
              [who('theo', 'Theo Kim'), 'Verda Robotics', 'VP Marketing, started in May'],
              [who('rina', 'Rina Sato'), 'Pallet Cloud', 'Already in your CRM']]),
      (lambda s: (ask(s, 'Hey Otto, could you find me 20 companies like Harbor & Pine and Northwind Health?'), used(s, 2, 'company search, CRM check'),
                  say(s, 'I matched on industry, size and location. Here are the closest ones.'),
                  table(s, ['Company', 'Industry', 'People'], [['Atlas Cargo', 'Logistics', '140'], ['Pallet Cloud', 'Software', '120'], ['Verda Robotics', 'Robotics', '85']]),
                  acts(s, ['Find the decision makers', 'Save companies']), s)[-1])(Scene('Lookalikes', cr('Otto', 'Find leads'))),
      s_save(18)])

page('product/outreach', 'Outreach', 'One workflow.', 'Email, LinkedIn and text.',
     'Build the steps once. Emails and texts send from your team\'s templates. LinkedIn steps go to the rep\'s To do, and they send those themselves.',
     [('Mail', 'Emails from each rep\'s own mailbox'), ('Check', 'LinkedIn steps land in the rep\'s To do'), ('Chat', 'Every reply in one list')],
     [(lambda s: (flow(s, [
          ('Users', 'When a lead is added', 'New fintech leads', True),
          ('Mail', 'Send email', 'Template: First touch', False),
          ('Clock', 'Wait 2 days', 'Stops if they reply', False),
          (logo('linkedin'), 'LinkedIn: connect', 'Goes to the owner\'s To do', False),
          ('Chat', 'Send text', 'Template: Quick check in', False)]), s)[-1])(Scene('Build', cr('Workflows', 'Fintech first touch'))),
      (lambda s: (rows(s, [
          (face('amara', True), 'Amara Okafor', 'Connect, Fintech first touch, due today', '<span class="fd-tag b">Connect</span>'),
          (face('diego', True), 'Diego Ruiz', 'Message, Fintech first touch, due today', '<span class="fd-tag p">Message</span>'),
          (face('jordan', True), 'Jordan Blake', 'Connect, Event follow up, due tomorrow', '<span class="fd-tag b">Connect</span>')], head='To do', right='Mine'),
          menu(s, [(ic('Copy', 'i14') + 'Copy text', ''), (ic('Check', 'i14') + 'I sent it', ''), (ic('X', 'i14') + 'Skip', ''), (ic('Ban', 'i14') + 'Not on LinkedIn', '')], on=1),
          toast(s, 'Marked as sent. Next: Diego Ruiz', None), s)[-1])(Scene('LinkedIn To do', cr('To do', 'Mine'))),
      (lambda s: (rows(s, [(ic_box('Chat'), 'Send text', 'From your texting number', tag('Live', 'g'))], each=False),
          bubble(s, 'Hi Amara, it\'s Sam from Northwind. Did my note about the March rollout reach you?', True, 'Sent 10:02 AM'),
          bubble(s, 'Yes, thanks. Can we talk Thursday?', False, '10:14 AM'),
          say(s, 'Amara replied by text, so her run stopped. The reply is in <b>Replies</b> with her owner.'), s)[-1])(Scene('Text', cr('People', 'Amara Okafor', 'Texts'))),
      (lambda s: (rows(s, [
          (face('amara', True), 'Amara Okafor', 'Text, Fintech first touch', tag('Interested', 'g')),
          (face('theo', True), 'Theo Kim', 'Email, Event follow up', tag('Meeting booked', 'p')),
          (face('leo', True), 'Leo Brandt', 'Email, Fintech first touch', tag('Out of office', 'o')),
          (face('marcus', True), 'Marcus Lee', 'Email, Renewal check in', tag('Not interested'))], head='Replies', right='All owners'),
          table(s, ['Workflow', 'Sent', 'Replies', 'Meetings'], [['Fintech first touch', '412', '38', '9'], ['Event follow up', '126', '21', '6']]), s)[-1])(Scene('Replies', cr('Outreach', 'Replies')))])

page('product/agentic-crm', 'Agentic CRM', 'Ask your CRM a question.', 'Otto answers with the proof.',
     'Otto reads every email, call and note. He answers with the source, suggests the updates, and nothing saves until you approve.',
     [('Sparkles', 'Answers with the quote and date'), ('Check', 'You approve every change'), ('Undo', 'Every merge and fill can be undone')],
     [s_ask_table('Hey Otto, which deals over $50k have no next step?', 4, 'list deals, read emails, read notes, check tasks',
                  'I found <b>3 deals</b> over $50k with no next step. Harbor &amp; Pine has the most at stake.',
                  ['Deal', 'Amount', 'Last touch'], [['Harbor &amp; Pine', '$126,500', 'Call, 9 days ago'], ['Verda Robotics', '$61,000', 'Email, 12 days ago'], ['Northwind Health', '$84,000', 'Meeting, 3 weeks ago']],
                  ['Suggest next steps', 'Open the list']),
      s_change('Update', 'Hey Otto, could you move Harbor & Pine to Proposal and log a note?', 'Here is what I will change.',
               [('Stage', 'Discovery → Proposal', by_otto()), ('Note', 'Pricing sent, they review it Friday', by_otto())], 'Harbor &amp; Pine updated'),
      s_merge('Clean'),
      (lambda s: (raw(s, f'<div class="fd-input">/<span style="color:#a3a3a3">Pick a skill</span><span class="fd-send">{ic("ArrowUp", "i14")}</span></div>'),
          menu(s, [(ic('Radar', 'i14') + 'Find leads', 'Team'), (ic('Building', 'i14') + 'Research an account', 'Team'), (ic('Calendar', 'i14') + 'Prep a meeting', 'Team'), (ic('Briefcase', 'i14') + 'Review the pipeline', 'Mine')], on=2),
          say(s, 'Running <b>Prep a meeting</b> for Pallet Cloud: reading the last 3 calls and 12 emails.'), s)[-1])(Scene('Skills', cr('Otto', 'Ask')))])

page('product/calls-email-intelligence', 'Calls &amp; Email Intelligence', 'Every call and email.', 'Turned into deal updates.',
     'A brief before each call, notes after it, and deal changes with the customer\'s own words. Email and WhatsApp land on the right record too.',
     [('Calendar', 'A brief before every meeting'), ('Video', 'Notes from Zoom, Google Meet and Teams'), ('Mail', 'Replies waiting on you come first')],
     [s_brief(), s_notes(), s_update(),
      (lambda s: (rows(s, [
          (face('amara', True), 'Amara Okafor', 'Can you send the security pack?', tag('Waiting on you', 'o')),
          (face('diego', True), 'Diego Ruiz', 'Pricing question for 60 seats', tag('Waiting on you', 'o')),
          (face('leo', True), 'Leo Brandt', 'Thanks, talk next week', '')], head='Emails to answer'),
          say(s, 'Draft for Amara, in your tone: <b>"Here is our security pack. Happy to walk your legal team through it on Thursday."</b>'),
          acts(s, ['Review and send', 'Edit']), s)[-1])(Scene('Inbox', cr('Emails', 'To answer')))])

# ---------------------------------------------------------------- Context
page('product/omniscience', 'Omniscience', 'Every email, call and meeting.', 'On the right record.',
     'Connect your inbox, calendar and call recorder once. From then on, everything lands on the right person and company, and Otto can recall it.',
     [('Mail', 'Gmail, Outlook and your calendar'), ('Orbit', 'Each item finds its person and company'), ('Sparkles', 'Ask Otto, get the exact words')],
     [(lambda s: (rows(s, [
          (ic_box(logo('gmail')), 'Gmail', '1,240 emails added this month', tag('Live', 'g')),
          (ic_box(logo('calendar')), 'Google Calendar', '86 meetings added this month', tag('Live', 'g')),
          (ic_box(logo('zoom')), 'Zoom', '31 calls with notes', tag('Live', 'g'))], head='Sources'),
          rows(s, [
          (ic_box('Mail'), 'Rina asked for pricing', 'Email, 9:14 AM', ''),
          (ic_box('Calendar'), 'Discovery call with Rina and Marcus', 'Meeting, Tue 10:00 AM', ''),
          (ic_box('Video'), 'Call notes added', 'Zoom, Tue 10:40 AM', '')], head=f'{face("rina", True)}Rina Sato, Pallet Cloud'), s)[-1])(Scene('Capture', cr('People', 'Rina Sato'))),
      (lambda s: (ask(s, 'Hey Otto, what did Pallet Cloud say about pricing?'), used(s, 3, 'search emails, search calls, read notes'),
          say(s, 'They asked for 40 seats at the yearly price and want a start in March.', '<b>"If we can start in March, 40 seats works for us."</b> Rina Sato, call on Nov 12'),
          acts(s, ['Open the call', 'Ask a follow up']), s)[-1])(Scene('Recall', cr('Otto', 'Ask'))),
      (lambda s: (fields(s, f'{ic("Building", "i14")}Pallet Cloud', [
          ('Industry', 'Software', '<span class="fd-by">Sync</span>'),
          ('Seats', '40', by_otto('Otto, from a call')),
          ('Budget owner', 'Marcus Lee', by_otto('Otto, from an email')),
          ('Owner', 'Sam Patel', '<span class="fd-by">Teammate</span>')], right='Every field shows its source'),
          say(s, '<b>Seats</b> came from the Nov 12 call. Click any field to see the quote behind it.'), s)[-1])(Scene('Sources', cr('Companies', 'Pallet Cloud')))])

page('product/data-model', 'Data model', 'Shape the CRM to fit.', 'How you really sell.',
     'Companies, people and opportunities are ready on day one. Add your own objects and fields, link them, and view any list as a table or a board.',
     [('Box', 'Your own objects, linked both ways'), ('Sparkles', 'Fields Otto fills from your conversations'), ('TableIcon', 'Tables, boards and saved views')],
     [(lambda s: (rows(s, [
          (ic_box('Building'), 'Companies', '1,284 records', ''),
          (ic_box('Users'), 'People', '5,906 records', ''),
          (ic_box('Dollar'), 'Opportunities', '312 records', '')], head='Objects', right='Ready on day one'),
          rows(s, [(ic_box('Folder', True), 'Projects', 'Linked to Companies and Opportunities', tag('New', 'g'))], each=False),
          toast(s, 'Created Projects', None), s)[-1])(Scene('Objects', cr('Settings', 'Objects'))),
      (lambda s: (fields(s, f'{face("amara", True)}Amara Okafor', [
          ('Title', 'VP Sales', ''),
          ('Seats wanted', '40', by_otto('Otto, from a call')),
          ('Competitor', 'Uses spreadsheets today', by_otto('Otto, from an email')),
          ('Renewal month', 'March', by_otto('Otto, from a call'))], right='Fields'),
          say(s, 'Name a field clearly and I fill it from your emails and calls, with the quote behind each value.'), s)[-1])(Scene('Fields', cr('People', 'Amara Okafor'))),
      (lambda s: (raw(s, '<div class="fd-lanes">'
          '<div class="fd-lane" style="--c:#3b82f6"><span><i></i>Discovery</span><div class="fd-mini"><b>Pallet Cloud</b><small>$42,000</small></div><div class="fd-mini"><b>Atlas Cargo</b><small>$18,000</small></div></div>'
          '<div class="fd-lane" style="--c:#a855f7"><span><i></i>Proposal</span><div class="fd-mini"><b>Harbor &amp; Pine</b><small>$126,500</small></div></div>'
          '<div class="fd-lane" style="--c:#16a34a"><span><i></i>Won</span><div class="fd-mini"><b>Northwind Health</b><small>$84,000</small></div></div>'
          '</div>', 'fd-pop'),
          rows(s, [(ic_box('Sliders'), 'Saved view: My open deals', 'Board, grouped by stage, sorted by amount', tag('Saved', 'g'))], each=False), s)[-1])(Scene('Views', cr('Opportunities', 'Board')))])

page('product/clean-data', 'Clean data', 'One record per customer.', 'Kept clean for you.',
     'Duplicates merge with their whole history. Work emails and company details fill in with their source. Every merge and fill can be undone.',
     [('Users', 'Duplicates merge, history kept'), ('Download', 'Missing details filled, with sources'), ('Undo', 'Undo any merge or fill')],
     [s_merge(),
      (lambda s: (fields(s, f'{ic("Building", "i14")}Verda Robotics', [
          ('Industry', 'Robotics', '<span class="fd-by">Filled</span>'),
          ('People', '85', '<span class="fd-by">Filled</span>'),
          ('Location', 'Austin, Texas', '<span class="fd-by">Filled</span>'),
          ('Work email', 'diego@verdarobotics.com', grade('A'))], right='Saved a minute ago'),
          toast(s, 'Filled 4 fields'), s)[-1])(Scene('Fill', cr('Companies', 'Verda Robotics'))),
      s_signals()])

page('product/meetings', 'Meetings', 'Walk in ready.', 'Walk out with the notes done.',
     'Otto writes a brief before each meeting. After the call, the summary, action items and transcript land on the deal, with updates for you to approve.',
     [('Calendar', 'A one page brief before each meeting'), ('Video', 'Works with Zoom, Google Meet and Teams'), ('Check', 'Deal updates with the customer\'s words')],
     [s_brief(), s_notes(), s_update()])

page('product/email-sync', 'Email sync', 'Connect your inbox.', 'Every thread finds its record.',
     'Sign in with Google or Microsoft. Past and new email sync, each thread lands on the right person and company, and the ones waiting on you come first.',
     [('Mail', 'Gmail and Outlook in one click'), ('Bell', 'Emails to answer, at the top'), ('Pencil', 'Otto drafts, you review and send')],
     [(lambda s: (rows(s, [(ic_box(logo('gmail')), 'Gmail', 'sam@northwind.com', tag('Connected', 'g'))], each=False),
          raw(s, '<div class="fd-card-h">Syncing past email</div><div style="padding:14px"><div class="fd-meter"><i style="--to:.82"></i></div><p style="margin:10px 0 0;color:#6c6c6d;font-size:12.5px">8,412 emails matched to 1,284 companies and 3,906 people</p></div>', 'fd-card'),
          toast(s, 'New email syncs as it arrives', None), s)[-1])(Scene('Connect', cr('Settings', 'Email'))),
      (lambda s: (rows(s, [
          (face('amara', True), 'Amara Okafor, Pallet Cloud', 'Can you send the security pack?', tag('Waiting on you', 'o')),
          (face('diego', True), 'Diego Ruiz, Verda Robotics', 'Pricing for 60 seats?', tag('Waiting on you', 'o')),
          (face('leo', True), 'Leo Brandt, Northwind Health', 'Thanks, see you Tuesday', ''),
          (face('theo', True), 'Theo Kim, Atlas Cargo', 'Notes from our call', '')], head='Emails to answer', right='Monday 9:00 AM'), s)[-1])(Scene('Focus', cr('Emails', 'To answer'))),
      (lambda s: (bubble(s, '<b>Amara Okafor</b><br>Can you send the security pack before Thursday?'),
          say(s, 'Draft in your tone: <b>"Hi Amara, here is our security pack. I can walk your legal team through it on Thursday."</b>'),
          acts(s, ['Send from Gmail', 'Edit'], press=True),
          toast(s, 'Sent from your Gmail', None), s)[-1])(Scene('Reply', cr('Emails', 'Amara Okafor')))])

# ---------------------------------------------------------------- Otto
page('product/ask-otto', 'Ask Otto', 'Ask about any deal.', 'Get the answer and the proof.',
     'Otto reads every email, call and note on the record. He answers with the quote behind it, and lays out any change for you to approve.',
     [('Chat', 'Ask in the app, on a record or in Slack'), ('Sparkles', 'The quote and date behind each answer'), ('Check', 'Nothing saves until you approve')],
     [(lambda s: (ask(s, 'Hey Otto, who signs off on the Harbor & Pine deal?'), used(s, 2, 'search emails, read notes'),
          say(s, '<b>Marcus Lee</b>, their CFO. Rina said he signs anything over $100k.', '<b>"Marcus signs off on anything over 100k."</b> Rina Sato, email on Nov 4'),
          acts(s, ['Open Marcus Lee', 'Ask a follow up']), s)[-1])(Scene('Answer', cr('Otto', 'Ask'))),
      s_ask_table('Hey Otto, could you list my deals closing this month?', 3, 'list deals, read stages, check last touch',
                  'You have <b>4 deals</b> closing this month, worth $289,500.',
                  ['Deal', 'Stage', 'Amount'], [['Harbor &amp; Pine', tag('Proposal', 'p'), '$126,500'], ['Northwind Health', tag('Contract', 'b'), '$84,000'], ['Verda Robotics', tag('Proposal', 'p'), '$61,000'], ['Atlas Cargo', tag('Discovery', 'o'), '$18,000']],
                  ['Save as a view', 'Export']),
      s_change('Act', 'Hey Otto, could you add Theo Kim from Atlas Cargo and log my call notes?', 'Here is what I will add.',
               [('New person', 'Theo Kim, Atlas Cargo', by_otto()), ('Note', 'Wants a pilot for 10 seats in January', by_otto())], 'Added Theo Kim and 1 note')])

page('product/skills', 'Skills', 'Your best playbook.', 'Run the same way by every rep.',
     'A skill is a written playbook for one job. Type / to pick one, or just ask and Otto picks the right skill himself.',
     [('Box', 'Ready-made skills to start with'), ('Pencil', 'Write your own in plain words'), ('Check', 'Every skill asks before it changes anything')],
     [(lambda s: (raw(s, f'<div class="fd-input">/<span style="color:#a3a3a3">Pick a skill</span><span class="fd-send">{ic("ArrowUp", "i14")}</span></div>'),
          menu(s, [(ic('Radar', 'i14') + 'Find leads', 'Team'), (ic('Building', 'i14') + 'Research an account', 'Team'), (ic('Calendar', 'i14') + 'Prep a meeting', 'Team'), (ic('Video', 'i14') + 'Wrap up a call', 'Team'), (ic('Briefcase', 'i14') + 'Review the pipeline', 'Mine')], on=1), s)[-1])(Scene('Pick', cr('Otto', 'Ask'))),
      (lambda s: (ask(s, '/Research an account Pallet Cloud'), used(s, 4, 'read record, search emails, search calls, read notes'),
          rows(s, [(ic_box('Check'), 'Who we know there', '3 people, Amara is the champion', ''), (ic_box('Check'), 'What they said', 'Want 40 seats live by March', ''), (ic_box('Check'), 'Risks', 'Legal needs the security pack', '')], head='Research an account'),
          acts(s, ['Save as a note', 'Ask a follow up']), s)[-1])(Scene('Run', cr('Otto', 'Ask'))),
      (lambda s: (fields(s, f'{ic("Box", "i14")}New skill', [
          ('Name', 'Renewal check', ''),
          ('When to use', 'An account renews in the next 60 days', ''),
          ('Step 1', 'Read the last 3 months of email and calls', ''),
          ('Step 2', 'List open issues and who raised them', ''),
          ('Shared with', 'The whole team', '')], right='Skills'),
          toast(s, 'Saved Renewal check', None), s)[-1])(Scene('Write', cr('Skills', 'New skill')))])

page('product/knowledge', 'Knowledge', 'Teach Otto your business.', 'Every answer follows it.',
     'Add your pricing, playbook and product details as pages, files or links. Otto answers from them and names the page he used.',
     [('Book', 'Pages, files or links'), ('Check', 'Answers name their source'), ('Pencil', 'Drafts in your team\'s voice')],
     [(lambda s: (rows(s, [
          (ic_box('Book'), 'Pricing 2026', 'Page, updated Monday', ''),
          (ic_box('Paperclip'), 'Sales playbook.pdf', 'File, 24 pages', ''),
          (ic_box('Globe'), 'tryomniscient.com/security', 'Link', '')], head='Knowledge', right='3 sources'),
          rows(s, [(ic_box('Upload', True), 'Brand voice.pdf', 'Added just now', tag('Ready', 'g'))], each=False), s)[-1])(Scene('Teach', cr('Knowledge'))),
      (lambda s: (ask(s, 'Hey Otto, what would 400 seats cost on Pro, paid yearly?'), used(s, 1, 'read knowledge'),
          say(s, '400 seats on Pro come to <b>$39,600 a month</b>, billed yearly.', 'From <b>Pricing 2026</b>, section "Pro"'),
          acts(s, ['Open Pricing 2026', 'Draft a reply']), s)[-1])(Scene('Answer', cr('Otto', 'Ask'))),
      (lambda s: (bubble(s, '<b>Diego Ruiz</b><br>What would 400 seats cost us?'),
          say(s, 'Draft in your team\'s voice, with prices from <b>Pricing 2026</b>. Review it and send it from your inbox.'),
          acts(s, ['Review and send', 'Edit']), s)[-1])(Scene('Draft', cr('Emails', 'Diego Ruiz')))])

page('product/workflows', 'Workflows', 'Pick the moment.', 'The steps run for you.',
     'Start from a stage change, a new lead, a booked meeting or an email. Add the steps, then watch every run and pause it when you want.',
     [('Branch', 'Triggers, waits and branches'), ('Mail', 'Email from your team\'s templates'), ('Pause', 'See every run, pause any time')],
     [(lambda s: (menu(s, [(ic('Dollar', 'i14') + 'Stage changes', 'Opportunities'), (ic('Users', 'i14') + 'A lead is added', 'People'), (ic('Calendar', 'i14') + 'A meeting is booked', 'Calendar'), (ic('Mail', 'i14') + 'An email arrives', 'Email')], on=0, head='<div style="padding:6px 10px 8px;font-weight:500;color:#0a0a0a">Start when</div>'),
          raw(s, f'<div class="fd-step fd-trig" style="width:auto"><span class="fd-ic">{ic("Dollar", "i14")}</span><span class="t"><b>Stage changes to Proposal</b><small>Opportunities</small></span></div>'), s)[-1])(Scene('Trigger', cr('Workflows', 'Proposal follow up'))),
      (lambda s: (flow(s, [
          ('Dollar', 'Stage changes to Proposal', 'Opportunities', True),
          ('Mail', 'Send email', 'Template: Proposal follow up', False),
          ('Clock', 'Wait 3 days', '', False),
          ('Branch', 'If they replied', 'Yes: stop. No: next step', False),
          (logo('slack'), 'Alert the owner in Slack', '#deals', False)]), s)[-1])(Scene('Steps', cr('Workflows', 'Proposal follow up'))),
      (lambda s: (rows(s, [
          (ic_box('Building'), 'Harbor &amp; Pine', 'Step 3 of 5, wait ends Thursday', tag('Waiting')),
          (ic_box('Building'), 'Verda Robotics', 'Replied to the email', tag('Replied', 'g')),
          (ic_box('Building'), 'Atlas Cargo', 'Owner alerted in Slack', tag('Notified', 'b'))], head='Runs', right=tag('Live', 'g')),
          acts(s, ['Pause', 'Edit steps']), s)[-1])(Scene('Runs', cr('Workflows', 'Proposal follow up')))])

# ---------------------------------------------------------------- Ecosystem
page('integrations', 'Apps', 'Connect your tools.', 'Bring your history with you.',
     'Each app has its own button. Sign in, approve, and Omniscient does the rest. Move over from your old CRM, with duplicates merged on the way.',
     [('Mail', 'Email, calendar and calls'), ('Download', 'Import from HubSpot, Salesforce and more'), ('Bell', 'Otto in Slack')],
     [(lambda s: (rows(s, [
          (ic_box(logo('gmail')), 'Gmail', 'Email', tag('Connected', 'g')),
          (ic_box(logo('calendar')), 'Google Calendar', 'Meetings', tag('Connected', 'g')),
          (ic_box(logo('zoom')), 'Zoom', 'Call notes', tag('Connected', 'g')),
          (ic_box(logo('slack')), 'Slack', 'Alerts and Ask Otto', '<span class="fd-acts"><span class="pri">Add to Slack</span></span>')], head='Apps', right='Settings'), s)[-1])(Scene('Connect', cr('Settings', 'Apps'))),
      (lambda s: (rows(s, [(ic_box(logo('hubspot')), 'Import from HubSpot', 'Companies, people, deals and notes', tag('Running', 'b'))], each=False),
          raw(s, '<div style="padding:14px;display:grid;gap:12px">'
              '<div><div style="display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:6px"><span>Companies</span><b style="font-weight:500">1,284</b></div><div class="fd-meter"><i></i></div></div>'
              '<div><div style="display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:6px"><span>People</span><b style="font-weight:500">5,906</b></div><div class="fd-meter"><i></i></div></div>'
              '<div><div style="display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:6px"><span>Deals</span><b style="font-weight:500">312</b></div><div class="fd-meter"><i style="--to:.7"></i></div></div></div>', 'fd-card'),
          toast(s, '41 duplicates merged on the way in', None), s)[-1])(Scene('Import', cr('Settings', 'Import'))),
      (lambda s: (rows(s, [(ic_box(logo('slack')), '#deals', 'Slack', '')], each=False),
          raw(s, f'<div class="fd-say">{face("Ot")}<p><b>Otto</b> <span style="color:#a3a3a3;font-size:11.5px">10:42 AM</span><br>Harbor &amp; Pine moved to <b>Proposal</b>. Rina asked for the security pack.</p></div>'),
          raw(s, f'<div class="fd-ask"><p>@Otto who is the budget owner?</p>{face("sam", True)}</div>'),
          say(s, '<b>Marcus Lee</b>, their CFO. Rina said so in an email on Nov 4.'), s)[-1])(Scene('Slack', cr('Slack', '#deals')))])
# Otto in Slack uses the owl, not a letter
D['integrations']['scenes'][2].parts[1] = D['integrations']['scenes'][2].parts[1].replace(face('Ot'), '<span class="fd-otto"><svg><use href="#otto"/></svg></span>')

page('product/whatsapp', 'WhatsApp', 'Every WhatsApp chat.', 'On the right person.',
     'Connect your WhatsApp Business number. Each message lands on the person with that phone number, and you can answer from their record.',
     [('Chat', 'Your team\'s business number'), ('Users', 'Matched by phone number'), ('Pencil', 'Approved templates after 24 hours')],
     [(lambda s: (rows(s, [(ic_box(logo('whatsapp')), 'WhatsApp Business', 'Sign in with Meta to connect', '')], each=False),
          menu(s, [(ic('Building', 'i14') + 'Northwind Sales', '+1 415 555 0142'), (ic('Building', 'i14') + 'Northwind Support', '+1 415 555 0177')], on=0, head='<div style="padding:6px 10px 8px;font-weight:500;color:#0a0a0a">Pick your number</div>'),
          toast(s, 'Connected Northwind Sales', None), s)[-1])(Scene('Connect', cr('Settings', 'WhatsApp'))),
      (lambda s: (rows(s, [(face('diego', True), 'Diego Ruiz', 'Verda Robotics, +1 512 555 0108', tag('WhatsApp', 'g'))], each=False),
          bubble(s, 'Hi Sam, can we move our call to Friday?', False, '9:41 AM'),
          bubble(s, 'Sure, Friday at 11 works. I will send a new invite.', True, '9:44 AM'),
          say(s, 'This chat is on <b>Diego Ruiz</b> and <b>Verda Robotics</b>, matched by his phone number.'), s)[-1])(Scene('Capture', cr('People', 'Diego Ruiz', 'WhatsApp'))),
      (lambda s: (rows(s, [(face('diego', True), 'Diego Ruiz', 'Last message 2 days ago', tag('Template needed', 'o'))], each=False),
          menu(s, [(ic('Copy', 'i14') + 'Meeting reminder', 'Approved'), (ic('Copy', 'i14') + 'Follow up after a demo', 'Approved')], on=1, head='<div style="padding:6px 10px 8px;font-weight:500;color:#0a0a0a">Pick a template</div>'),
          bubble(s, 'Hi Diego, thanks for your time on Friday. Here is the summary we talked about.', True, 'Template, sent'), s)[-1])(Scene('Reply', cr('People', 'Diego Ruiz', 'WhatsApp')))])

page('product/chrome-extension', 'Chrome extension', 'Save anyone you find.', 'See their record beside the page.',
     'On a profile, a company page or a search, save what you see in one click. The side panel shows what your CRM already knows.',
     [('Download', 'Save up to 10 people at a time'), ('Users', 'Owner, stage and last email beside the page'), ('Check', 'LinkedIn To do items, ready to send')],
     [(lambda s: (rows(s, [(face('amara', True), 'Amara Okafor', 'VP Sales at Pallet Cloud, San Francisco', '<span class="fd-acts"><span class="pri fd-press" style="--p:2">Save</span></span>')], head='Profile page', each=False),
          s.take(1),
          toast(s, 'Saved Amara Okafor to People', None),
          fields(s, f'{ic("Users", "i14")}In your CRM', [('Owner', 'Sam Patel', ''), ('Company', 'Pallet Cloud', ''), ('Work email', 'amara@palletcloud.com', grade('A'))]), s)[-1])(Scene('Save', cr('Extension', 'Profile'))),
      (lambda s: (fields(s, f'{ic("Building", "i14")}Pallet Cloud', [('Owner', 'Sam Patel', ''), ('Deal stage', 'Proposal', ''), ('Last email', 'Security pack sent, Tuesday', ''), ('Note', 'Wants 40 seats live by March', '')], right='Side panel'), s)[-1])(Scene('See', cr('Extension', 'Side panel'))),
      (lambda s: (rows(s, [(face('diego', True), 'Diego Ruiz', 'LinkedIn message, Fintech first touch', tag('To do', 'b'))], each=False),
          raw(s, '<div style="padding:12px 14px;font-size:12.5px;color:#171717">Hi Diego, thanks for connecting. We help sales teams keep every call and email on the right record. Open to a short call next week?</div>', 'fd-card'),
          acts(s, ['I sent it', 'Copy text', 'Skip'], press=True),
          toast(s, 'Marked as sent. Next: Jordan Blake', None), s)[-1])(Scene('To do', cr('Extension', 'To do')))])

page('product/mcp', 'MCP', 'Your CRM in Claude.', 'And ChatGPT and Cursor.',
     'Add one address to your AI app, sign in and approve. It reads and updates the same records your team sees.',
     [('Code', 'One address, one sign in'), ('SearchIcon', 'Search, open and update records'), ('Orbit', 'The same memory Otto uses')],
     [(lambda s: (code(s, ['<i># Claude: Settings, Connectors, Add</i>', '<b>Name</b>     Omniscient', '<b>URL</b>      https://app.tryomniscient.com/api/mcp', '', '<em>✓</em> Signed in as sam@northwind.com', '<em>✓</em> Approved for Northwind']), s)[-1])(Scene('Connect', cr('Claude', 'Connectors'))),
      (lambda s: (ask(s, 'Which of my deals have gone 2 weeks without a reply?'), used(s, 2, 'Omniscient: search, get_record'),
          say(s, '<b>Verda Robotics</b> and <b>Atlas Cargo</b>. Both last heard from you 15 days ago.'),
          table(s, ['Deal', 'Owner', 'Last reply'], [['Verda Robotics', 'Sam Patel', '15 days ago'], ['Atlas Cargo', 'Sam Patel', '15 days ago']]), s)[-1])(Scene('Ask', cr('Claude', 'New chat'))),
      (lambda s: (ask(s, 'Add a note to Verda Robotics: send the 60 seat quote Monday.'), used(s, 1, 'Omniscient: add_note'),
          say(s, 'Done. The note is on Verda Robotics in Omniscient.'),
          toast(s, 'Note saved to Omniscient', None), s)[-1])(Scene('Update', cr('Claude', 'New chat')))])

page('developers', 'Developers', 'Build on your CRM.', 'With one simple API.',
     'Create a key in Settings, choose read or write, and send your first request. Webhooks tell your app the moment something changes.',
     [('Code', 'REST API for every object'), ('Settings', 'Scoped keys you can revoke'), ('Bell', 'Webhooks for each change')],
     [(lambda s: (fields(s, f'{ic("Code", "i14")}New key', [('Name', 'Billing sync', ''), ('Access', 'Read and write', ''), ('Key', 'omn_••••••••3f9a', '')], right='Settings, Apps, Developers'),
          toast(s, 'Key created. Copy it now', None), s)[-1])(Scene('Key', cr('Settings', 'Developers'))),
      (lambda s: (code(s, ['<b>curl</b> https://app.tryomniscient.com/api/v1/accounts?domain=palletcloud.com \\', '  -H "Authorization: Bearer $OMNI_KEY"', '', '<i>200 OK</i>', '{ "data": [{', '    "id": "3b6f0c2e-…",', '    "name": "Pallet Cloud",', '    "domain": "palletcloud.com"', '}] }']), s)[-1])(Scene('Request', cr('Terminal'))),
      (lambda s: (rows(s, [
          (ic_box('Bell'), 'opportunity.stage_changed', 'Harbor &amp; Pine, Discovery → Proposal', tag('200', 'g')),
          (ic_box('Bell'), 'contact.created', 'Theo Kim, Atlas Cargo', tag('200', 'g')),
          (ic_box('Bell'), 'meeting.booked', 'Pallet Cloud, Thursday 2:00 PM', tag('200', 'g'))], head='Webhook deliveries', right='https://billing.example.com/hooks'), s)[-1])(Scene('Webhooks', cr('Settings', 'Webhooks')))])
