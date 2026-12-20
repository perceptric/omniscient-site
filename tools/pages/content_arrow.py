# The copy for the shared parts in arrow.py, page by page: the pinned tabs (each with its own scene) and the bento
# cards. Scenes come from content_demos.py where a page already had them; the new ones are below. People and companies
# in the scenes are made-up examples, as on the rest of the site.
# Rules for the words: plain and short, no capitals for labels, Otto never writes LinkedIn messages, texts or contract
# text; LinkedIn steps go to the rep's To do and the rep sends them by hand; texts go out from the team's own numbers
# and templates; nothing saves to the CRM without a click.
from demo import Scene, ask, used, say, table, rows, fields, acts, toast, flow, raw, menu, bubble, face, logo, tag, by_otto, ic_box
from content_demos import D, cr, who, grade, s_brief, s_notes, s_update, s_ask_table
from ui import ic
from arrow import (ui_list, ui_table, ui_pills, ui_chat, ui_fields, ui_flow, ui_stats, ui_code, ui_lanes, ui_bubbles, ui_menu,
                   ui_acts, ui_meters, img, face as fc, ico, tag as tg, SIGNUP, MCP_URL)

sc = lambda slug, i: D[slug]['scenes'][i]


def P(s):
    """'Icon text; Icon text; Icon text' -> [(icon, text)]."""
    return [tuple(x.strip().split(' ', 1)) for x in s.split(';')]


def T(k, a, b, p, pts, link, scene, tab=None):
    return dict(k=k, a=a, b=b, p=p, pts=P(pts), link=link, scene=scene, tab=tab or k)


L = lambda name, slug: (f'See {name}', f'/{slug}/')

# ---------------------------------------------------------------- new scenes


def n_mailboxes():
    s = Scene('Mailboxes', cr('Outreach', 'Mailboxes'))
    k = s.take(1)
    items = [('sam@trynorthwind.com', 'Sending', '84 of 100 today', '.84', 'g'), ('sam@getnorthwind.com', 'Sending', '61 of 100 today', '.61', 'g'),
             ('rina@trynorthwind.com', 'Warming up', 'Day 4, 60 a day', '.6', 'o'), ('rina@getnorthwind.com', 'Warming up', 'Day 2, 40 a day', '.4', 'o')]
    body = ''
    for m, st, sub, p, tone in items:
        kk = s.take(1)
        body += (f'<div class="fd-row fd-x fd-l" style="--k:{kk}">{ic_box("Mail")}<span class="t"><b>{m}</b><small>{sub}</small></span>'
                 f'<span class="r" style="width:120px;display:grid;gap:5px;justify-items:end">{tag(st, tone)}<span class="fd-meter" style="width:100%;--k:{kk}"><i style="--to:{p}"></i></span></span></div>')
    s.add(f'<div class="fd-card fd-x" style="--k:{k}"><div class="fd-card-h">{ic("Mail", "i14")}Sending mailboxes<span class="r">One pool for Fintech first touch</span></div>{body}</div>')
    say(s, 'Each mailbox stays under its daily limit, and new ones warm up from <b>20 a day</b>, adding 10 a day.')
    toast(s, 'Next send in 4 minutes, from rina@trynorthwind.com', None)
    return s


def n_deliver():
    s = Scene('Deliverability', cr('Outreach', 'Domains'))
    fields(s, f'{ic("Globe", "i14")}trynorthwind.com', [
        ('SPF', 'Set up', tag('Pass', 'g')),
        ('DKIM', 'Set up', tag('Pass', 'g')),
        ('DMARC', 'p=quarantine', tag('Pass', 'g'))], right='Checked before the first send')
    table(s, ['Address', 'Grade', 'Send'], [
        [who('amara', 'amara@palletcloud.com'), grade('A'), 'Yes'],
        [who('diego', 'diego.ruiz@verda.io'), grade('B'), 'Yes'],
        [who('jordan', 'info@atlascargo.com'), tag('F', 'r'), 'Skipped']], head='Addresses in this run', right='Graded A to F')
    toast(s, 'Bounces above 3%: sending paused on its own', None)
    return s


def n_focus():
    s = Scene('Focus', cr('Otto', 'Ask'))
    ask(s, 'Hey Otto, where should I spend my time this week?', 'sam')
    used(s, 3, 'list deals, read emails, check meetings')
    say(s, 'Three deals are close and one needs you personally. <b>Harbor &amp; Pine</b> is waiting on your pricing.')
    table(s, ['Deal', 'Why now', 'Amount'], [
        [who('rina', 'Harbor &amp; Pine'), 'Waiting on your pricing', '$126,500'],
        [who('amara', 'Pallet Cloud'), 'Call on Thursday', '$57,600'],
        [who('theo', 'Atlas Cargo'), 'Quiet for 12 days', '$18,000']], hide=(1,))
    acts(s, ['Draft the pricing email', 'Prep Thursday'])
    return s


def n_board():
    s = Scene('Forecast', cr('Opportunities', 'Board'))
    raw(s, '<div class="fd-lanes">'
        '<div class="fd-lane" style="--c:#3b82f6"><span><i></i>Discovery</span><div class="fd-mini"><b>Atlas Cargo</b><small>$18,000</small></div><div class="fd-mini"><b>Verda Robotics</b><small>$61,000</small></div></div>'
        '<div class="fd-lane" style="--c:#a855f7"><span><i></i>Proposal</span><div class="fd-mini"><b>Harbor &amp; Pine</b><small>$126,500</small></div><div class="fd-mini"><b>Pallet Cloud</b><small>$57,600</small></div></div>'
        '<div class="fd-lane" style="--c:#16a34a"><span><i></i>Commit</span><div class="fd-mini"><b>Northwind Health</b><small>$84,000</small></div></div>'
        '</div>', 'fd-pop')
    say(s, 'Pallet Cloud moved to Proposal today.', '<b>"We want 40 seats live by March."</b> Amara Okafor, call on Dec 12')
    rows(s, [(ic_box('Dollar'), 'Forecast this quarter', 'Commit $84,000, best case $268,100', tag('Updated', 'g'))], each=False)
    return s


def n_handoff():
    s = Scene('Handoff', cr('Workflows', 'Demo booked'))
    flow(s, [
        ('Calendar', 'A demo is booked', 'From the website form', True),
        ('Users', 'Set the owner', 'By territory', False),
        ('StickyNote', 'Write the prep brief', 'Everything the lead did so far', False),
        (logo('slack'), 'Post in Slack', '#new-demos', False)])
    toast(s, 'Theo Kim is with Sam Patel. Brief ready.', None)
    return s


def n_learn():
    return s_ask_table('Hey Otto, which lead sources turned into deals this quarter?', 3, 'list deals, read sources, group',
                       '<b>Webinars</b> brought the fewest leads but the most pipeline. Software companies with 50 to 200 people closed fastest.',
                       ['Source', 'Deals', 'Pipeline'], [['Webinar', '9', '$412,000'], ['Website form', '14', '$298,500'], ['Lead list', '11', '$187,000'], ['Event', '4', '$96,000']],
                       ['Save as a dashboard', 'Ask a follow up'])


def n_renewals():
    s = Scene('Renewals', cr('Companies', 'Renewing soon'))
    rows(s, [
        (ic_box('Building'), 'Northwind Health', 'Renews Feb 1, 60 seats', tag('Brief ready', 'g')),
        (ic_box('Building'), 'Harbor &amp; Pine', 'Renews Feb 14, quiet for 3 weeks', tag('At risk', 'r')),
        (ic_box('Building'), 'Verda Robotics', 'Renews Mar 3, asked about more seats', tag('Grow', 'b'))], head='Renewals in the next 90 days', right='Owner: Leo Brandt')
    say(s, '<b>Harbor &amp; Pine</b> has not answered in 3 weeks and their champion changed teams. I suggest a call this week.')
    acts(s, ['Open the brief', 'Book a call'])
    return s


def n_pitches():
    s = Scene('Pitches', cr('Pitches', 'Board'))
    raw(s, '<div class="fd-lanes">'
        '<div class="fd-lane" style="--c:#3b82f6"><span><i></i>First call</span><div class="fd-mini"><b>Bluebird Travel</b><small>Rebrand, $40,000</small></div><div class="fd-mini"><b>Lindqvist Law</b><small>Website, $28,000</small></div></div>'
        '<div class="fd-lane" style="--c:#a855f7"><span><i></i>Pitch</span><div class="fd-mini"><b>Harbor Dental</b><small>Retainer, $9,000 a month</small></div></div>'
        '<div class="fd-lane" style="--c:#16a34a"><span><i></i>Signed</span><div class="fd-mini"><b>Pallet Cloud</b><small>Launch, $64,000</small></div></div>'
        '</div>', 'fd-pop')
    say(s, '<b>Harbor Dental</b> pitches Thursday. Their last email asked about reporting, so lead with it.')
    acts(s, ['Prep the pitch', 'Open Harbor Dental'])
    return s


def n_recap():
    s = Scene('Recap', cr('Meetings', 'Harbor Dental, monthly review'))
    rows(s, [(ic_box(logo('meet')), 'Call ended, 41 minutes', 'Summary, action items and transcript', tag('On the client', 'g'))], each=False)
    raw(s, '<div class="fd-card-h">' + ic('Mail', 'i14') + 'Recap draft<span class="r">' + by_otto('by Otto') + '</span></div>'
        '<div style="padding:12px 14px;font-size:12.5px;line-height:1.6;color:#171717">Hi Maya, thanks for today. We agreed to move the spring campaign to April 2 and add a monthly report. I will send the first draft by Friday.</div>', 'fd-card')
    acts(s, ['Review and send', 'Edit'], press=True)
    toast(s, 'Sent from your Gmail', None)
    return s


def n_capture():
    s = Scene('Capture', cr('People', 'New leads'))
    rows(s, [
        (ic_box('Globe'), 'Website form: Book a demo', 'Theo Kim, Atlas Cargo', tag('New', 'g')),
        (ic_box(logo('facebook')), 'Facebook lead ad', 'Leo Brandt, Northwind Health', tag('New', 'g')),
        (ic_box(logo('instagram')), 'Instagram lead ad', 'Diego Ruiz, Verda Robotics', tag('Merged', 'b'))], head='Leads today', right='3 sources')
    fields(s, f'{face("theo", True)}Theo Kim', [
        ('Company', 'Atlas Cargo, 140 people', '<span class="fd-by">Filled</span>'),
        ('Work email', 'theo@atlascargo.com', grade('A')),
        ('Source', 'Website form, Dec 16', '')], right='Created from the form')
    return s


def n_route():
    s = Scene('Route', cr('Workflows', 'New inbound lead'))
    flow(s, [
        ('Users', 'A lead arrives', 'Form, webhook or lead ad', True),
        ('Briefcase', 'Set the owner', 'Round robin across the team', False),
        (logo('slack'), 'Alert the owner in Slack', '#inbound', False),
        ('Mail', 'Send the first email', 'From the owner\'s mailbox, template: Thanks for reaching out', False)])
    toast(s, 'Theo Kim is with Sam Patel. First email sent.', None)
    return s


def n_send():
    s = Scene('Sending', cr('Emails', 'Drafts'))
    rows(s, [(face('amara', True), 'Reply to Amara Okafor', 'Here is our security pack, ready for Thursday', tag('Draft', 'o'))], head='Waiting for you', each=False)
    rows(s, [(ic_box('Workflow'), 'Proposal follow up', '3 email templates, approved by Sam Patel', tag('Approved', 'g'))], head='Workflows', each=False)
    say(s, 'I never send on my own. A draft goes out when you click Send, and workflows only send the templates you approved.')
    rows(s, [(ic_box(logo('gmail')), 'Your Gmail', 'Read only. Nothing is deleted or edited.', tag('Connected', 'g'))], each=False)
    return s


def n_privacy():
    s = Scene('Privacy', cr('Settings', 'Email privacy'))
    menu(s, [(ic('Users', 'i14') + 'Everything', 'Team sees full threads'), (ic('Clock', 'i14') + 'Only that it happened', 'Date and people'), (ic('Ban', 'i14') + 'Nothing', 'Kept private')],
         on=1, head='<div style="padding:6px 10px 8px;font-weight:500;color:#0a0a0a">What the team sees from my inbox</div>')
    rows(s, [(ic_box('Ban'), 'Do not track', 'family.com, lawfirm.com, 2 people', tag('3 rules'))], each=False)
    toast(s, 'Saved. The rule holds for everyone on the team.', None)
    return s


def n_control():
    s = Scene('Control', cr('Companies', 'Pallet Cloud', 'History'))
    fields(s, f'{ic("Pencil", "i14")}Suggested change', [('Seats', '30 → 40', by_otto()), ('Quote', '"40 seats works for us."', '')], right='Waiting for you')
    acts(s, ['Accept', 'Skip'], press=True)
    rows(s, [
        (ic_box('Check'), 'Seats changed to 40', 'Accepted by Sam Patel, just now', '<span class="fd-acts"><span>Undo</span></span>'),
        (ic_box('Users'), 'Merged Pallet Cloud Inc.', 'By Omniscient, Dec 2', '<span class="fd-acts"><span>Undo</span></span>')], head='History')
    return s


# ---------------------------------------------------------------- tabs, page by page
pros = 'product/prospecting'
TABS = {}

TABS['home'] = [
    T('Prospecting', 'Tell Otto who you want to reach, and he finds them.', '',
      'Tell Otto who you want to reach in plain words. He searches 808M+ professional profiles, finds work emails and saves the leads you pick straight into your CRM.',
      'Radar Plain words, no filters to learn; Mail Work emails with an A to F send grade; Bell Job changes and hiring on every lead', L('Prospecting', pros), sc(pros, 0)),
    T('Outreach', 'Add your saved leads to a workflow to contact them.', '',
      'Add leads to a workflow. Emails go out from each rep\'s own mailbox and texts from your team\'s own numbers, both from your templates. LinkedIn steps land in the rep\'s To do, and the rep sends them by hand.',
      'Mail Email from each rep\'s own mailbox; Check LinkedIn steps in the rep\'s To do; Chat Every reply in one list', L('Outreach', 'product/outreach'), sc('product/outreach', 0)),
    T('Agentic CRM', 'Ask your CRM a question and see where the answer came from.', '',
      'Otto reads every email, call and note. He answers with the source, suggests the updates, and nothing saves until you click.',
      'Sparkles The quote and date behind each answer; Check You approve every change; Undo Every change can be undone', L('Agentic CRM', 'product/agentic-crm'), sc('product/agentic-crm', 0)),
    T('Calls and email', 'Otto updates your deals after every call and email.', '',
      'After each call, Otto suggests the new stage, amount and next step, each with the customer\'s own words beside it. One click and the deal is current.',
      'Video Zoom, Google Meet and Teams; Mail Gmail, Outlook and WhatsApp; Check Updates with the quote behind them', ('See Calls &amp; Email Intelligence', '/product/calls-email-intelligence/'), sc('product/calls-email-intelligence', 2), 'Calls and email'),
    T('Meetings', 'Get a brief before each meeting and notes after it.', '',
      'A one-page brief lands before every meeting: who is coming, what they said last time and what is still open. After the call, the summary and action items land on the deal.',
      'Calendar A brief before every meeting; StickyNote Summary and action items after; Users Shared with the right people', L('Meetings', 'product/meetings'), sc('product/meetings', 0)),
    T('Chrome extension', 'Save people from any web page and see their record beside it.', '',
      'On a profile, a company page or a search, save what you see in one click, up to 10 people at a time. The side panel shows what your CRM already knows.',
      'Download Up to 10 people per click; Users Owner, stage and last email beside the page; Ban Never browses or messages for you', ('See the Chrome extension', '/product/chrome-extension/'), sc('product/chrome-extension', 0), 'Chrome'),
]

t_describe = T('Agentic prospecting', 'Describe your buyer.', 'Otto builds the list.',
               'Say the role, industry, company size, location and recent moves in plain words. Otto turns it into a search plan, shows a first set of leads to check the fit, then runs the full list.',
               'Radar Plain words, no filters to learn; Sparkles The reason each lead fits; Users People already in your CRM marked', L('Find leads', 'product/find-leads'), sc(pros, 0), 'Describe')
t_save = T('Contact data', 'Pick your leads.', 'They save with work emails.',
           'Tick the leads you want and click Save. They land in People and Companies with work emails and company details filled in. Nothing saves until you click.',
           'Mail Work emails from 130M validated addresses; Check An A to F send grade on each email; Building Industry, size and location filled in', L('Clean data', 'product/clean-data'), sc(pros, 1), 'Save')
t_signals = T('Buying signals', 'Reach out', 'when the timing is right.',
              'Omniscient watches every saved contact for job changes, new roles and hiring. When a past champion moves to a new company, that company becomes your next warm lead.',
              'Briefcase Job changes, checked every two weeks; Building New roles and hiring; Globe The company behind each form fill', L('Expansion', 'solutions/expansion'), sc(pros, 2), 'Signals')
t_flow = T('Outreach workflows', 'Turn saved leads', 'into a first touch.',
           'Add the leads you saved to a workflow. Emails go out from each rep\'s own mailbox and texts from your team\'s numbers, both from your own templates. LinkedIn steps land in the rep\'s To do, and every reply comes back to one list.',
           'Mail Email from each rep\'s own mailbox; Check LinkedIn steps sent by the rep, by hand; Chat Every reply in one Replies list', L('Outreach', 'product/outreach'), sc('product/outreach', 0), 'Outreach')
t_ext = T('Chrome extension', 'Save anyone', 'you find on the web.',
          'On a profile, a company page or a search, the extension saves what you are looking at in one click, up to 10 people at a time, and shows their record beside the page.',
          'Download Up to 10 people per click; Users Their record beside the page; Ban Only acts when you click', ('See the Chrome extension', '/product/chrome-extension/'), sc('product/chrome-extension', 0), 'Chrome')
TABS[pros] = [t_describe, t_save, t_signals, t_flow, t_ext]

t_build = T('Sequencing', 'Build the workflow once.', 'It starts when people are added.',
            'Tell Otto who to reach and when. He lays out emails, waits and branches around your team\'s own templates. A run stops the moment someone replies or books a meeting.',
            'Users Starts when people are added; Mail Emails from your own templates; Pause Stops on a reply or a booked meeting', L('Workflows', 'product/workflows'), sc('product/outreach', 0), 'Build')
t_todo = T('LinkedIn steps', 'LinkedIn steps', 'land in the rep\'s To do.',
           'Otto never writes or sends LinkedIn messages. Each LinkedIn step waits in the owner\'s To do with your team\'s template, and the rep sends it by hand, then marks it sent.',
           'Check One list of steps due today; Copy Your team\'s template, ready to copy; Users Sent by the rep, by hand', ('See the Chrome extension', '/product/chrome-extension/'), sc('product/outreach', 1), 'To do')
t_replies = T('Replies and reports', 'Every reply in one list,', 'every result in one report.',
              'Replies collects every answer your workflows get, sorted by label, with the owner shown. Reports show sends, replies and meetings for each workflow.',
              'Chat Replies sorted by label; Users The owner on every reply; TableIcon Sends, replies and meetings by workflow', ('See Calls &amp; Email Intelligence', '/product/calls-email-intelligence/'), sc('product/outreach', 3), 'Replies')
TABS['product/outreach'] = [
    t_build,
    T('Sending mailboxes', 'Mailboxes and domains,', 'set up for you.',
      'Get sending mailboxes from inside Omniscient, billed per mailbox, or connect your own Gmail, Microsoft 365 or SMTP. Mailboxes pool together, so one workflow sends from several and keeps each under its limit.',
      'Mail 100 emails a day per mailbox by default; Clock Warm-up from 20, adding 10 a day; Users One pool for the whole team', L('Email sync', 'product/email-sync'), n_mailboxes(), 'Mailboxes'),
    T('Deliverability', 'Protect your domain', 'before the first send.',
      'Omniscient checks SPF, DKIM and DMARC, grades each address from A to F before the first email and warms new mailboxes up slowly. When bounces rise, sending pauses on its own.',
      'Check Domain checks before sending; Mail An A to F grade on every address; Pause Automatic pause when bounces rise', L('Security', 'security'), n_deliver()),
    t_todo, t_replies]

t_ask = T('Ask Otto', 'Ask your CRM a question.', 'Otto answers with the proof.',
          'Ask about any account, deal or person in plain words. Otto reads every email, call and note and answers with the quote and date behind each fact.',
          'Sparkles The quote and date behind each answer; Chat Ask in the app, in Slack or by voice; Users Grounded in your own records', L('Ask Otto', 'product/ask-otto'), sc('product/agentic-crm', 0), 'Ask')
t_update_card = T('Updates', 'Tell Otto what changed.', 'Approve it in one click.',
                  'Ask Otto to move a deal, add a person or log a note. He lays out every change on a card first, and nothing saves until you approve it.',
                  'Check A card before every change; Undo Undo after saving; Clock A full history on every field', L('Omniscience', 'product/omniscience'), sc('product/agentic-crm', 1), 'Update')
t_clean = T('Clean data', 'One record per customer,', 'kept clean for you.',
            'Duplicates merge with their full history kept. Missing emails and company details fill in with their source, and every merge and fill can be undone.',
            'Users Duplicates merged, history kept; Download Missing details filled, with sources; Undo Undo any merge or fill', L('Clean data', 'product/clean-data'), sc('product/agentic-crm', 2), 'Clean')
t_skills = T('Skills', 'Your playbook,', 'run the same way every time.',
             'Skills are written playbooks for each job: research an account, prep a meeting, review the pipeline. Type / to pick one, or let Otto choose.',
             'Box Ready-made skills to start with; Pencil Write your own in plain words; Check Every skill asks before it changes anything', L('Skills', 'product/skills'), sc('product/agentic-crm', 3))
t_mcp = T('Ecosystem', 'Use it from Claude,', 'ChatGPT or Cursor.',
          'Connect your AI app over MCP and it reads and updates the same records your team sees. The REST API and webhooks are there when you build your own.',
          'Code One address, one sign-in; SearchIcon Search, open and update records; Orbit The same memory Otto uses', L('MCP', 'product/mcp'), sc('product/mcp', 1), 'MCP')
TABS['product/agentic-crm'] = [t_ask, t_update_card, t_clean, t_skills, t_mcp]

t_brief = T('Meeting prep', 'Walk into every call', 'with the full picture.',
            'Before every external meeting a one-page brief lands: who is on the call, what they said last time, what is still open and where the deal stands.',
            'Calendar A brief before every meeting; Users Who is coming and what they care about; Sparkles Drawn from the whole account history', L('Meetings', 'product/meetings'), sc('product/calls-email-intelligence', 0), 'Brief')
t_notes = T('Call notes', 'Notes and next steps,', 'written for you.',
            'After each call on Zoom, Google Meet or Teams, the summary, action items and full transcript land on the right deal. Add the recording bot when you want the audio too.',
            'Video Zoom, Google Meet and Teams; StickyNote Summary and action items; SearchIcon Searchable transcripts', L('Omniscience', 'product/omniscience'), sc('product/calls-email-intelligence', 1), 'Notes')
t_upd = T('Deal updates', 'The deal updates itself,', 'with the quote behind it.',
          'Otto suggests stage, amount and next step changes with the customer\'s own words beside each one. MEDDICC and BANT fill in from what buyers say, and nothing changes until you accept.',
          'Check The quote behind every update; TableIcon MEDDICC and BANT from calls; Undo Nothing changes until you accept', L('Agentic CRM', 'product/agentic-crm'), sc('product/calls-email-intelligence', 2), 'Update')
t_inbox = T('Email intelligence', 'Replies waiting on you', 'come first.',
            'Gmail and Outlook sync in one click, past and new. Threads waiting on you rise to the top, and Otto drafts the answer in your voice for you to send from your own inbox.',
            'Mail Gmail and Outlook in one click; Bell Emails to answer, at the top; Pencil Drafts you review and send', L('Email sync', 'product/email-sync'), sc('product/calls-email-intelligence', 3), 'Email')
t_wa = T('WhatsApp', 'Every WhatsApp chat', 'on the right person.',
         'Connect your WhatsApp Business number and every message lands on the person with that number, next to their email and meetings.',
         'Chat Your team\'s business number; Users Matched by phone number; Sparkles Ask Otto what a customer said', L('WhatsApp', 'product/whatsapp'), sc('product/whatsapp', 1))
TABS['product/calls-email-intelligence'] = [t_brief, t_notes, t_upd, t_inbox, t_wa]

TABS['product/omniscience'] = [
    T('Capture', 'Connect your inbox once.', 'Everything finds its record.',
      'Connect your inbox, calendar and call recorder once. From then on every email, meeting and call lands on the right person and company, with no logging.',
      'Mail Gmail, Outlook and your calendar; Orbit Each item finds its person and company; Ban Private email stays private', L('Email sync', 'product/email-sync'), sc('product/omniscience', 0)),
    T('Recall', 'Ask what was said.', 'Get the exact words.',
      'What did Pallet Cloud say about pricing? Who signs off? Otto answers in a line and shows the quote and the day it was said.',
      'Sparkles Answers in seconds; Chat The quote and its date; SearchIcon Across email, calls and notes', L('Ask Otto', 'product/ask-otto'), sc('product/omniscience', 1)),
    T('Trust', 'Every field shows', 'where it came from.',
      'A teammate, a sync, or Otto with the quote behind it. When the forecast is on the line, you know which numbers to trust.',
      'Check Otto suggests, your team approves; Clock A full history of every change; Undo Anything can be undone', L('Data model', 'product/data-model'), sc('product/omniscience', 2))]

TABS['product/data-model'] = [
    T('Objects', 'Model what', 'your business runs on.',
      'Companies, people and opportunities are ready on day one. Add your own record types, like Projects, and link them to anything else.',
      'Box Your own objects; Branch Linked both ways; Building Ready on day one', L('Agentic CRM', 'product/agentic-crm'), sc('product/data-model', 0)),
    T('Fields', 'Fields', 'that fill themselves.',
      'Text, numbers, currency, dates, picklists, people and relations. Name a field clearly and Otto fills it from your conversations, with the quote behind each value.',
      'Tag Picklists in your own colors; Sparkles Otto suggests values with the quote; Check You approve what saves', L('Ask Otto', 'product/ask-otto'), sc('product/data-model', 1)),
    T('Views', 'Every leader', 'sees their own view.',
      'Switch any list between a table and a board, filter and sort it, then save the views each team opens every morning.',
      'TableIcon Tables and boards; FilterIcon Filters and sorts; Sliders Saved views for each team', L('Workflows', 'product/workflows'), sc('product/data-model', 2))]

TABS['product/clean-data'] = [
    T('Merge', 'One record per customer,', 'always.',
      'When the same company or person shows up twice, Omniscient folds them into one and keeps every email, call and note. Every merge can be undone.',
      'Users Duplicates found as records arrive; Orbit Every email, call and note kept; Undo Undo any merge', L('Data model', 'product/data-model'), sc('product/clean-data', 0)),
    T('Fill', 'Complete profiles,', 'with their source.',
      'Save a person and Omniscient finds their work email. Save a company and it adds industry, size and location, each tagged with where it came from.',
      'Mail Work emails for people you save; Building Industry, size and location; Tag Every value tagged with its source', L('Find leads', 'product/find-leads'), sc('product/clean-data', 1)),
    T('Watch', 'Know when', 'a contact changes jobs.',
      'When a contact moves to a new company, you hear about it that week. A buyer who already trusts you is your warmest way into a new account.',
      'Briefcase Job changes, checked every two weeks; Building Hiring and new roles; Users Warm leads from past champions', L('Expansion', 'solutions/expansion'), sc('product/clean-data', 2))]

TABS['product/meetings'] = [
    dict(t_brief, scene=sc('product/meetings', 0), link=L('Calls &amp; Email Intelligence', 'product/calls-email-intelligence')),
    dict(t_notes, scene=sc('product/meetings', 1)),
    dict(t_upd, scene=sc('product/meetings', 2))]

TABS['product/email-sync'] = [
    T('Connect', 'Connect your inbox.', 'Every thread finds its record.',
      'Sign in with Google or Microsoft. Past and new email syncs, and each thread lands on the right person and company.',
      'Mail Gmail and Outlook in one click; Clock Your history comes along; Ban You choose what the team sees', L('Security', 'security'), sc('product/email-sync', 0)),
    T('Focus', 'Two buyers are waiting.', 'Their threads come first.',
      'Monday morning, the emails that need an answer sit at the top. Everything else stays on the record until you need it.',
      'Bell Emails to answer, at the top; Users The person and company on each thread; Orbit The whole team sees the relationship', ('See Calls &amp; Email Intelligence', '/product/calls-email-intelligence/'), sc('product/email-sync', 1)),
    T('Reply', 'Otto drafts the reply.', 'You send it from your inbox.',
      'Otto drafts replies from the full account history, in your tone. You read it, change it and send it from your own Gmail or Outlook.',
      'Pencil Drafts in your tone; Book Prices and terms from Knowledge; Mail Sent by you, from your inbox', L('Knowledge', 'product/knowledge'), sc('product/email-sync', 2))]

TABS['product/ask-otto'] = [
    T('Answers', 'Ask about any deal.', 'Get the answer and the proof.',
      'Otto reads every email, call and note on the record and shows the quote behind his answer, with the day it was said.',
      'Chat Ask in the app, on a record or in Slack; Sparkles The quote and date behind each answer; SearchIcon Across every email, call and note', L('Omniscience', 'product/omniscience'), sc('product/ask-otto', 0), 'Answer'),
    T('Lists', 'Ask for a list.', 'Save it as a view.',
      'List my deals closing this month. Otto pulls them with stage, amount and last touch, ready to save as a view or export.',
      'TableIcon Lists from one sentence; Sliders Save any answer as a view; Download Export to CSV', L('Data model', 'product/data-model'), sc('product/ask-otto', 1)),
    T('Actions', 'Hand Otto the busywork.', 'Approve it in one click.',
      'Ask Otto to add a person, log your call notes or move a deal. He lays out every change on a card, and nothing saves until you approve.',
      'Check Review every change before it saves; Undo Undo after saving; Clock A full audit trail', L('Skills', 'product/skills'), sc('product/ask-otto', 2))]

TABS['product/find-leads'] = [
    T('Describe', 'Ask for your buyers.', 'Otto brings back the list.',
      'Say the role, industry, size or place in your own words. Otto shows his plan in one line, then the people who fit, with the ones already in your CRM marked.',
      'SearchIcon Role, industry, size and place; Sparkles The reason each one fits; Users Existing contacts flagged', L('Prospecting', pros), sc('product/find-leads', 0)),
    T('Lookalikes', 'Name your best customers.', 'Find more like them.',
      'Point Otto at the accounts you want more of and he finds companies that match on industry, size and location, then the decision makers inside them.',
      'Building Companies like your best ones; Users Decision makers at each one; Globe 249 countries to search', L('Prospecting', pros), sc('product/find-leads', 1)),
    T('Save', 'Save the ones you want.', 'Emails come filled in.',
      'Pick the leads you want and click Save. They land in People with work emails and a send grade, and you hear when they change jobs.',
      'Mail Work emails filled in; Check Saved only when you click; Bell Job changes on every lead', L('Clean data', 'product/clean-data'), sc('product/find-leads', 2))]

TABS['product/skills'] = [
    T('Pick', 'Any job,', 'one keystroke away.',
      'Each skill has a name and a line on when to use it. Type / to choose one, or just ask and Otto picks the right skill himself.',
      'Box Ready-made skills to start with; Users Team skills and your own; Sparkles Otto picks the skill for you', L('Ask Otto', 'product/ask-otto'), sc('product/skills', 0)),
    T('Run', 'Research an account', 'the way your best rep does.',
      'A skill runs the same steps every time: read the record, the emails and the calls, then write up who you know, what they said and the risks.',
      'Check The same steps on every run; SearchIcon Reads emails, calls and notes; StickyNote Saves the result as a note', L('Knowledge', 'product/knowledge'), sc('product/skills', 1)),
    T('Write', 'Write your own', 'in plain words.',
      'Describe when to use it, then the steps. Owners and admins share skills with the whole team, and anyone can write their own.',
      'Pencil No code, just steps; Users Shared with the team; Ban Skills follow Otto\'s rules on every run', L('Workflows', 'product/workflows'), sc('product/skills', 2))]

TABS['product/knowledge'] = [
    T('Teach', 'Teach Otto your business.', 'Pages, files or links.',
      'Write a page, upload a file or paste a link. Pricing, playbooks, product details and brand voice all work.',
      'Book Pages you write and edit; Paperclip Files and links; Folder Organized in folders', L('Skills', 'product/skills'), sc('product/knowledge', 0)),
    T('Answer', 'Right on every number.', 'With the page it used.',
      'A customer asks what 400 seats will cost. Otto answers from your pricing page and names the page he used.',
      'Dollar Prices from your own pages; Book The source named on every answer; Check Answers your team can check', L('Ask Otto', 'product/ask-otto'), sc('product/knowledge', 1)),
    T('Draft', 'Follow-ups', 'in your team\'s voice.',
      'Otto writes follow-ups with the right prices and terms, in the tone your team set. People review them and send them.',
      'Pencil Drafts in your voice; Mail Sent by people, from their inbox; Ban Never writes contract text', L('Email sync', 'product/email-sync'), sc('product/knowledge', 2))]

TABS['product/workflows'] = [
    T('Trigger', 'Pick the moment.', 'The steps run for you.',
      'A stage change, a new lead, a booked meeting or an incoming email. Choose the moment, then add the steps.',
      'Dollar Stage and field changes; Calendar Meetings and emails; Clock Schedules and webhooks', L('Outreach', 'product/outreach'), sc('product/workflows', 0)),
    T('Steps', 'Your motion,', 'step by step.',
      'Send from your team\'s templates, wait, branch on a reply, update a field or alert the owner in Slack.',
      'Mail Emails from your templates; Branch Waits and branches; Bell Slack alerts for the owner', L('Skills', 'product/skills'), sc('product/workflows', 1)),
    T('Runs', 'See every run.', 'Pause it any time.',
      'Every workflow shows who is in it, what ran and what is next. Pause, edit or delete it whenever you want.',
      'Users Who is in each workflow; Clock What ran and what is next; Pause Pause or edit any time', L('Apps', 'integrations'), sc('product/workflows', 2))]

TABS['integrations'] = [
    T('Connect', 'Connect your tools.', 'One sign-in each.',
      'Every app has its own button, like Connect Gmail or Add to Slack. Sign in, approve, and Omniscient does the rest. No API keys.',
      'Check No API keys; Users Each teammate connects their own inbox; X Disconnect any time', L('Email sync', 'product/email-sync'), sc('integrations', 0)),
    T('Import', 'Bring your history.', 'Duplicates merge on the way in.',
      'Move companies, people, deals and notes from HubSpot, Salesforce, Attio or Pipedrive, or a CSV file.',
      'Download HubSpot, Salesforce, Attio and Pipedrive; TableIcon Or a CSV file; Users Duplicates merged', L('Clean data', 'product/clean-data'), sc('integrations', 1)),
    T('Slack', 'Otto,', 'inside Slack.',
      'Ask Otto from any channel, and get an alert when a deal moves or a customer replies.',
      'Chat Ask Otto in any channel; Bell Alerts when deals move; Sparkles Answers with their source', L('Ask Otto', 'product/ask-otto'), sc('integrations', 2))]

TABS['product/whatsapp'] = [
    T('Connect', 'Your business number,', 'in one click.',
      'Sign in with Meta and pick your WhatsApp Business number. From then on every message to and from it lands in Omniscient.',
      'Chat The official WhatsApp Business platform; Check Pick the number your team sends from; Download Messages from the Business app come along', L('Apps', 'integrations'), sc('product/whatsapp', 0)),
    T('Capture', 'Every chat', 'on the right person.',
      'Each message is matched to a person by phone number, even one saved without its country code. A new number becomes a new person.',
      'Users Matched by phone number; Paperclip Photos, files and voice notes noted; Orbit The whole team sees the chat', L('Omniscience', 'product/omniscience'), sc('product/whatsapp', 1)),
    T('Reply', 'Answer from the record.', 'Templates after 24 hours.',
      'Write back from the person\'s WhatsApp tab, from your business number. After 24 hours without a reply from them, pick one of your approved templates.',
      'Chat Sent from your business number; Copy Approved templates after 24 hours; Check Every reply saved on the record', ('See Calls &amp; Email Intelligence', '/product/calls-email-intelligence/'), sc('product/whatsapp', 2))]

TABS['product/chrome-extension'] = [
    T('Save', 'Save anyone you find.', 'Up to 10 at a time.',
      'Save the profile you are on, their company, search results or a company\'s people. Only when you click.',
      'Users Profiles and companies; Download Up to 10 per click; Ban Never browses or scrolls for you', L('Find leads', 'product/find-leads'), sc('product/chrome-extension', 0)),
    T('See', 'Their whole record,', 'beside the page.',
      'The side panel shows what your CRM already knows: owner, deal stage, last email and notes.',
      'Users Owner and stage; Mail Last email and notes; Orbit The same record your team sees', L('Omniscience', 'product/omniscience'), sc('product/chrome-extension', 1)),
    T('To do', 'Your team\'s message,', 'ready for you to send.',
      'LinkedIn steps from a workflow wait in your To do with the team\'s template filled in. You read it, send it yourself and mark it sent.',
      'Copy The team\'s template, filled in; Check Mark it sent in one click; Ban Never sends on its own', L('Outreach', 'product/outreach'), sc('product/chrome-extension', 2))]

TABS['product/mcp'] = [
    T('Connect', 'Your CRM in Claude.', 'And ChatGPT and Cursor.',
      'Add one address to your AI app, sign in and approve. Keys are there for teams that prefer them.',
      'Code One address, one sign-in; Settings Or an API key from Settings; Ban Revoke access any time', L('Developers', 'developers'), sc('product/mcp', 0)),
    T('Ask', 'Ask your assistant', 'about any deal.',
      'Your assistant searches records and reads their history, so the answer matches what your team sees in the CRM.',
      'SearchIcon Search and full history; Orbit The same memory Otto uses; Users Your permissions still apply', L('Omniscience', 'product/omniscience'), sc('product/mcp', 1)),
    T('Update', 'Update the CRM', 'without leaving the chat.',
      'Add a note, create a person or update a deal from Claude, ChatGPT or Cursor. Read-only or read and write, your choice.',
      'Pencil Create and update records; StickyNote Add notes; Settings Read-only or read and write', L('Ask Otto', 'product/ask-otto'), sc('product/mcp', 2))]

TABS['developers'] = [
    T('Keys', 'Scoped keys', 'in seconds.',
      'Owners and admins create keys in Settings, Apps, Developers. Name each one, choose read or write, and revoke it any time.',
      'Settings Read-only or read and write; X Named, revocable keys; Clock 600 requests a minute per key', L('MCP', 'product/mcp'), sc('developers', 0)),
    T('API', 'One pattern', 'for every object.',
      'Companies, people, deals, notes, activities, owners and custom records share the same list, get, create and update calls.',
      'Code REST and JSON; Box Custom records included; Check The same calls everywhere', L('Data model', 'product/data-model'), sc('developers', 1)),
    T('Webhooks', 'Know the moment', 'anything changes.',
      'Give a URL and pick the events. Each change arrives as JSON the moment it happens.',
      'Bell Pick the events; Code JSON on every change; Check Delivery status for each event', L('Workflows', 'product/workflows'), sc('developers', 2))]

t_leads = T('Leads', 'Describe your buyer.', 'Get the list with emails.',
            'Say who you want to reach in plain words. Otto builds the list with work emails, and you save the best ones with one click.',
            'Radar Plain words, no filters to learn; Mail Work emails with a send grade; Check Saved only when you click', L('Prospecting', pros), sc(pros, 0))
TABS['for/founders'] = [
    T('Pipeline', 'Ask where to focus.', 'Otto shows you why.',
      'Sunday night, ask Otto where to spend your week. He shows which deals are close and which need you, with the reason for each.',
      'Handshake Deals that are close; Clock Deals that went quiet; Sparkles The reason for each', L('Ask Otto', 'product/ask-otto'), n_focus()),
    t_leads,
    dict(t_brief, k='Prep', a='A brief before', b='every call you take.', tab='Prep'),
    T('Follow-up', 'No call', 'without a next step.',
      'After each call, Otto updates the deal and drafts the follow-up in your voice. You review it and send it from your own inbox.',
      'Check The deal updated with proof; Pencil A draft in your voice; Mail Sent by you, from your inbox', L('Email sync', 'product/email-sync'), sc('product/email-sync', 2))]

TABS['for/sales'] = [
    dict(t_brief, k='Prep', a='Prepared', b='for every meeting.', tab='Prep'),
    dict(t_upd, k='Update', a='The CRM', b='updates itself.', p='After each call, Otto suggests the new stage, amount and next step, with the customer\'s own words as proof. One click to approve.'),
    T('Forecast', 'A pipeline', 'leadership can trust.',
      'Every stage change is backed by what the customer said. When leadership asks why a deal moved, the answer is on the record.',
      'TableIcon Board and forecast; Chat The quote behind each move; Clock A history on every deal', L('Agentic CRM', 'product/agentic-crm'), n_board()),
    dict(t_todo, k='LinkedIn steps', a='LinkedIn steps,', b='ready in your To do.', tab='To do')]

TABS['for/marketing'] = [
    T('Target', 'Target accounts,', 'by asking.',
      'Describe your ideal customer, or name your best ones, and get matching companies and people with emails, ready for the next campaign.',
      'Building Lookalikes of your best customers; Users The people inside each one; Mail Work emails included', L('Find leads', 'product/find-leads'), sc('product/find-leads', 1)),
    T('Handoff', 'Every handoff', 'arrives warm.',
      'When a lead books a meeting, a workflow sets the owner, writes a prep brief and posts in Slack.',
      'Users The right owner, right away; StickyNote A brief before the first call; Bell A Slack alert for the owner', L('Workflows', 'product/workflows'), n_handoff()),
    T('Learn', 'Invest where', 'revenue comes from.',
      'Ask which sources, industries and company sizes become deals, then plan the next campaign around the answer.',
      'Radar Pipeline by source; Building Pipeline by industry and size; Sparkles Answers from your own deals', L('Ask Otto', 'product/ask-otto'), n_learn())]

t_history = T('History', 'The whole relationship,', 'before every call.',
              'Ask about any account and see what they bought, what they asked for and what they said last time, with the source behind each answer.',
              'Orbit Every email, call and note; Sparkles The quote behind each answer; Users Anyone on the team can step in', L('Omniscience', 'product/omniscience'), sc('product/omniscience', 1))
t_renew = T('Renewals', 'Renewals,', 'managed ahead of time.',
            'Renewal dates live on the record. A workflow alerts the owner and prepares an account brief weeks before the date.',
            'Calendar Renewal dates on the record; StickyNote A brief weeks ahead; Bell The owner alerted in time', L('Workflows', 'product/workflows'), n_renewals())
TABS['for/customer-success'] = [t_history, t_renew,
    dict(t_signals, k='Signals', a='Risk,', b='surfaced early.', p='When an account goes quiet or a key contact changes jobs, Otto flags it while there is still time to act.', link=L('Clean data', 'product/clean-data'))]

TABS['for/agencies'] = [
    T('Pitches', 'Your new business,', 'at a glance.',
      'Track pitches from first call to signed, in your own stages. See what is close and what needs a push.',
      'Handshake Pitches in your own stages; Sparkles What to lead with, from their emails; Clock What needs a push', L('Data model', 'product/data-model'), n_pitches()),
    T('Clients', 'Every client', 'on one record.',
      'Every email, call and note with a client sits on one record, so anyone can step in when the account lead is out.',
      'Orbit Email, calls and notes together; Users Anyone can step in; Ban Private email stays private', L('Omniscience', 'product/omniscience'), sc('product/omniscience', 0)),
    T('Recaps', 'Recaps', 'that impress clients.',
      'After each client call, Otto writes the recap and next steps. You review it and send it the same afternoon.',
      'Video Notes from every client call; Pencil A recap in your voice; Mail Sent by you, from your inbox', L('Meetings', 'product/meetings'), n_recap())]

TABS['solutions/outbound'] = [
    dict(t_describe, k='Find', a='Build the list', b='in one sentence.', tab='Find', link=L('Prospecting', pros)),
    dict(t_build, k='Reach', a='Start the campaign', b='when people are added.', tab='Reach', link=L('Outreach', 'product/outreach')),
    dict(t_replies, k='Reply', a='Answer every reply', b='in one place.', tab='Reply'),
    dict(t_brief, k='Meet', a='Walk into the first call', b='ready.', tab='Meet')]

TABS['solutions/inbound'] = [
    T('Capture', 'Every form and lead ad,', 'on one record.',
      'Website forms, webhooks and Facebook and Instagram lead ads create people and companies, with emails and company details filled in and duplicates merged.',
      'Globe Website forms and webhooks; Users Facebook and Instagram lead ads; Check Duplicates merged', L('Clean data', 'product/clean-data'), n_capture()),
    T('Route', 'The right owner,', 'right away.',
      'A workflow starts the moment a lead arrives. It sets the owner, sends a Slack alert and sends the first email from that owner\'s mailbox.',
      'Briefcase The owner set on arrival; Bell A Slack alert; Mail The first email from the owner\'s mailbox', L('Workflows', 'product/workflows'), n_route()),
    dict(t_brief, k='Meet', a='Prepped', b='for the first call.', p='A brief lands before the meeting with everything the lead did so far, so the first call starts where the buyer is.', tab='Meet')]

TABS['solutions/expansion'] = [
    dict(t_history, k='History', a='The whole story', b='before every call.'),
    dict(t_renew, a='Renewals', b='you see coming.'),
    dict(t_signals, k='Champions', a='Follow champions', b='to their next company.', p='When a happy customer moves to a new company, Omniscient tells you. Their new company becomes your next warm lead.', tab='Champions', link=L('Prospecting', pros))]

TABS['security'] = [
    T('Sending', 'It reads.', 'You decide what goes out.',
      'Omniscient reads your email and calendar to keep records current. It sends only when you click Send, or when you publish a workflow whose emails you approved. It never deletes or edits anything in your inbox.',
      'Pencil Drafts wait for you to send them; Workflow Workflow emails need your approval; Ban Your inbox is never changed', L('Email sync', 'product/email-sync'), n_send()),
    T('Privacy', 'Every inbox', 'gets its own rule.',
      'Each person chooses what the team sees from their inbox: everything, only that a conversation happened, or nothing. A do-not-track list keeps people and domains out entirely.',
      'Users Your rule, set per inbox; Ban A do-not-track list; Check Held in the database for everyone', L('Omniscience', 'product/omniscience'), n_privacy()),
    T('Control', 'Otto asks', 'before anything changes.',
      'When Otto suggests an update, it shows the quote it came from and waits for you. Every change is saved in the history, and you can undo it.',
      'Check A card before every change; Clock Full history on every field; Undo Undo and delete anything', L('Agentic CRM', 'product/agentic-crm'), n_control())]


# ---------------------------------------------------------------- bento cards
W, N = 'w', ''
CARDS = {
    'data': ('Search', '808M+ professionals', 'People and companies in 249 countries, with work emails from 130M validated addresses.',
             ui_stats([('808M+', 'profiles'), ('130M', 'validated emails'), ('249', 'countries')])),
    'leads': ('Describe the buyer,', 'get the list', 'Plain words in, people out, with the reason each one fits and the ones already in your CRM marked.',
              ui_list([(fc('amara'), 'Amara Okafor', 'VP Sales, Pallet Cloud', tg('A', 'g')), (fc('diego'), 'Diego Ruiz', 'Head of Sales, Verda Robotics', tg('A', 'g')),
                       (fc('jordan'), 'Jordan Blake', 'Sales Director, Atlas Cargo', tg('B', 'b')), (fc('sam'), 'Sam Patel', 'VP Revenue, Northwind Health', tg('In CRM'))], 'Leads', '1,240 match')),
    'signals': ('Know when', 'buyers move', 'Job changes, new roles and hiring on every saved contact, checked every two weeks.',
                ui_list([(fc('rina'), 'Rina Sato moved to Pallet Cloud', 'Was a customer at Harbor &amp; Pine', tg('Job change', 'p')),
                         (ico('Building'), 'Atlas Cargo is hiring 4 sellers', 'Austin and Denver', tg('Hiring', 'o')),
                         (fc('leo'), 'Leo Brandt joined Northwind Health', 'Head of Marketing', tg('New role', 'b'))])),
    'emails': ('Work emails', 'with a send grade', 'Every address is graded A to F before the first email, so you know which ones are safe to send to.',
               ui_table(['Email', 'Grade'], [['amara@palletcloud.com', tg('A', 'g')], ['diego.ruiz@verda.io', tg('A', 'g')], ['jblake@atlascargo.com', tg('B', 'b')], ['info@atlascargo.com', tg('F', 'r')]])),
    'lookalikes': ('Companies like', 'your best customers', 'Name the accounts you want more of and Otto finds the closest matches.',
                   ui_list([(ico('Building'), 'Atlas Cargo', 'Logistics, 140 people', tg('92% match', 'g')), (ico('Building'), 'Pallet Cloud', 'Software, 120 people', tg('88% match', 'g')),
                            (ico('Building'), 'Verda Robotics', 'Robotics, 85 people', tg('81% match', 'b'))], 'Like Harbor &amp; Pine')),
    'workflow': ('Workflows that', 'run on their own', 'Start from a new lead, a stage change or a booked meeting, then let the steps run.',
                 ui_flow([('Users', 'When a lead is added', 'Fintech leads'), ('Mail', 'Send email', 'Template: First touch'), ('Clock', 'Wait 2 days', 'Stops on a reply'),
                          (f'<img src="/assets/logos/linkedin.svg" alt="" width="14" height="14">', 'LinkedIn: connect', 'To the rep\'s To do')])),
    'linkedin': ('LinkedIn steps,', 'sent by your reps', 'Each step waits in the rep\'s To do with your template. The rep sends it by hand.',
                 ui_list([(fc('amara'), 'Amara Okafor', 'Connect, due today', '<span class="ax-acts"><span class="pri">I sent it</span></span>'),
                          (fc('diego'), 'Diego Ruiz', 'Message, due today', '<span class="ax-acts"><span>Copy text</span></span>'),
                          (fc('jordan'), 'Jordan Blake', 'Connect, due tomorrow', tg('To do'))], 'To do', 'Mine')),
    'texts': ('Texts from', 'your team\'s numbers', 'Text steps send your team\'s own templates from your texting number. A reply stops the run.',
              ui_bubbles([('Hi Amara, it\'s Sam from Northwind. Did my note about the March rollout reach you?', True, 'Sent 10:02 AM'), ('Yes, thanks. Can we talk Thursday?', False, '10:14 AM')])),
    'replies': ('Every reply', 'in one list', 'Replies from every workflow, sorted by label, with the owner on each one.',
                ui_list([(fc('amara'), 'Amara Okafor', 'Text, Fintech first touch', tg('Interested', 'g')), (fc('theo'), 'Theo Kim', 'Email, Event follow up', tg('Meeting booked', 'p')),
                         (fc('leo'), 'Leo Brandt', 'Email, Fintech first touch', tg('Out of office', 'o'))], 'Replies', 'All owners')),
    'mailboxes': ('Mailboxes,', 'set up for you', 'Get sending mailboxes inside Omniscient or connect your own. New ones warm up slowly.',
                  ui_meters([(ico('Mail'), 'sam@trynorthwind.com', '84 of 100', '.84'), (ico('Mail'), 'rina@trynorthwind.com', '60 a day', '.6'), (ico('Mail'), 'rina@getnorthwind.com', '40 a day', '.4')], 'Sent today')),
    'deliver': ('Domain checks', 'before the first send', 'SPF, DKIM and DMARC are checked, and sending pauses on its own when bounces rise.',
                ui_list([(ico('Check'), 'SPF', 'trynorthwind.com', tg('Pass', 'g')), (ico('Check'), 'DKIM', 'trynorthwind.com', tg('Pass', 'g')), (ico('Check'), 'DMARC', 'p=quarantine', tg('Pass', 'g'))])),
    'ask': ('Ask anything,', 'get the quote', 'Otto answers from your own emails, calls and notes, with the words and the day they were said.',
            ui_chat('Who signs off on the Harbor &amp; Pine deal?', '<b>Marcus Lee</b>, their CFO.', '"Marcus signs off on anything over 100k." Rina Sato, Nov 4')),
    'approve': ('Nothing saves', 'until you approve', 'Every change Otto suggests shows up on a card with its source, and waits for you.',
                ui_fields('Suggested changes', [('Stage', 'Discovery → Proposal', ''), ('Amount', '$42,000 → $57,600', ''), ('Next step', 'Send the security pack', '')], 'From today\'s call') + ui_acts(['Accept all', 'Edit'])),
    'undo': ('Undo', 'any change', 'Every merge, fill and update is in the history, with who made it and a way back.',
             ui_list([(ico('Check'), 'Stage moved to Proposal', 'Sam Patel accepted, 2 min ago', '<span class="ax-acts"><span>Undo</span></span>'),
                      (ico('Users'), 'Merged Pallet Cloud Inc.', 'Omniscient, yesterday', '<span class="ax-acts"><span>Undo</span></span>'),
                      (ico('Download'), 'Filled 4 fields', 'Verda Robotics, Dec 2', '<span class="ax-acts"><span>Undo</span></span>')], 'History')),
    'skills': ('Skills for', 'every job', 'Type / and pick a playbook, or let Otto choose the right one.',
               ui_menu([('Radar', 'Find leads', 'Team'), ('Building', 'Research an account', 'Team'), ('Calendar', 'Prep a meeting', 'Team'), ('Briefcase', 'Review the pipeline', 'Mine')], on=1, head='/ Pick a skill')),
    'knowledge': ('Answers from', 'your own pages', 'Pricing, playbooks and product details. Otto names the page behind every answer.',
                  ui_list([(ico('Book'), 'Pricing 2026', 'Page, updated Monday', ''), (ico('Paperclip'), 'Sales playbook.pdf', 'File, 24 pages', ''), (ico('Globe'), 'tryomniscient.com/security', 'Link', '')], 'Knowledge', '3 sources')),
    'model': ('Objects', 'shaped your way', 'Companies, people and opportunities on day one, plus your own record types.',
              ui_list([(ico('Building'), 'Companies', '1,284 records', ''), (ico('Users'), 'People', '5,906 records', ''), (ico('Dollar'), 'Opportunities', '312 records', ''),
                       (ico('Folder', True), 'Projects', 'Linked to Companies', tg('New', 'g'))], 'Objects')),
    'merge': ('One record', 'per customer', 'Duplicates merge with every email, call and note kept, and any merge can be undone.',
              ui_fields('Pallet Cloud', [('Website', 'palletcloud.com', ''), ('Emails', '221, all kept', ''), ('People', '14', '')], tg('Merged', 'g'))),
    'brief': ('A brief before', 'every meeting', 'Who is coming, what they said last time and what is still open, on one page.',
              ui_fields('Today 2:00 PM, Pallet Cloud', [('Who', 'Amara Okafor, Diego Ruiz', ''), ('Last time', 'Asked about the 400 seat price', ''), ('Open', 'Who signs off on the budget?', '')], 'Brief by Otto')),
    'notes': ('Notes after', 'every call', 'Summary, action items and transcript land on the deal as the call ends.',
              ui_list([(img('Zoom'), 'Call ended, 32 minutes', 'Summary, action items, transcript', tg('On the deal', 'g')),
                       (ico('Check'), 'Send the security pack', 'Owner: you, by Friday', ''), (ico('Calendar'), 'Book a call with their CFO', 'Amara will share times', '')])),
    'meddicc': ('MEDDICC', 'from what buyers say', 'On Pro, the fields fill in from calls, each with the quote behind it.',
                ui_fields('Harbor &amp; Pine', [('Metrics', 'Cut admin time by half', ''), ('Economic buyer', 'Marcus Lee, CFO', ''), ('Decision date', 'Before March', ''), ('Champion', 'Rina Sato', '')], 'MEDDICC')),
    'inbox': ('Replies waiting', 'on you come first', 'The threads that need an answer sit at the top, with the person and company on each.',
              ui_list([(fc('amara'), 'Amara Okafor', 'Can you send the security pack?', tg('Waiting on you', 'o')), (fc('diego'), 'Diego Ruiz', 'Pricing for 60 seats?', tg('Waiting on you', 'o')),
                       (fc('leo'), 'Leo Brandt', 'Thanks, see you Tuesday', '')], 'Emails to answer')),
    'whatsapp': ('WhatsApp chats', 'on the right person', 'Every message from your business number lands on the person with that phone number.',
                 ui_bubbles([('Hi Sam, can we move our call to Friday?', False, '9:41 AM'), ('Sure, Friday at 11 works. I will send a new invite.', True, '9:44 AM')])),
    'capture': ('Every conversation', 'on one timeline', 'Connect once and email, meetings, calls and chats land on the right person and company.',
                ui_list([(img('Gmail'), 'Gmail', '1,240 emails this month', tg('Live', 'g')), (img('Google Calendar'), 'Google Calendar', '86 meetings', tg('Live', 'g')),
                         (img('Zoom'), 'Zoom', '31 calls with notes', tg('Live', 'g')), (img('WhatsApp'), 'WhatsApp Business', '212 messages', tg('Live', 'g'))], 'Sources')),
    'apps': ('Connect', 'your tools', 'One sign-in each, no API keys. Disconnect any time.',
             ui_pills(['Gmail', 'Outlook', 'Google Calendar', 'Zoom', 'Google Meet', 'Teams', 'Slack', 'HubSpot', 'Salesforce', 'WhatsApp'])),
    'import': ('Bring', 'your old CRM', 'Companies, people, deals and notes move over, with duplicates merged on the way.',
               ui_meters([(img('HubSpot'), 'Companies', '1,284', '1'), (img('HubSpot'), 'People', '5,906', '1'), (img('HubSpot'), 'Deals', '312', '.7')], 'Import from HubSpot')),
    'slack': ('Otto', 'in Slack', 'Ask from any channel and get an alert when a deal moves.',
              ui_chat('@Otto who is the budget owner at Harbor &amp; Pine?', '<b>Marcus Lee</b>, their CFO. Rina said so in an email on Nov 4.')),
    'mcp': ('Your CRM in', 'Claude and ChatGPT', 'Add one address to your AI app and it reads and updates the same records your team sees.',
            ui_pills(['Claude', 'ChatGPT', 'Cursor']) + '<div class="ax-chips">' + ''.join(f'<code>{t}</code>' for t in ['search', 'get_record', 'list_records', 'update_record', 'add_note']) + '</div>'),
    'api': ('An API', 'for every object', 'The same list, get, create and update calls for companies, people, deals, notes and your own records.',
            ui_code(['<i>GET</i>  /api/v1/accounts', '<i>GET</i>  /api/v1/contacts', '<i>POST</i> /api/v1/opportunities', '<i>PATCH</i> /api/v1/opportunities/:id', '<em>200 OK</em>  600 requests a minute per key'])),
    'webhooks': ('Webhooks', 'the moment it changes', 'Pick the events and get JSON at your URL as each change happens.',
                 ui_list([(ico('Bell'), 'opportunity.stage_changed', 'Harbor &amp; Pine, to Proposal', tg('200', 'g')), (ico('Bell'), 'contact.created', 'Theo Kim, Atlas Cargo', tg('200', 'g')),
                          (ico('Bell'), 'meeting.booked', 'Pallet Cloud, Thursday', tg('200', 'g'))], 'Deliveries')),
    'extension': ('Save anyone', 'in one click', 'The Chrome extension saves the page you are on, up to 10 people at a time, and only when you click.',
                  ui_list([(fc('amara'), 'Amara Okafor', 'VP Sales at Pallet Cloud', '<span class="ax-acts"><span class="pri">Save</span></span>'),
                           (fc('diego'), 'Diego Ruiz', 'Head of Sales at Verda Robotics', tg('In CRM'))], 'Profile page')),
    'pipeline': ('Your pipeline', 'at a glance', 'A board for every stage, with the quote behind every move.',
                 ui_lanes([('Discovery', '#3b82f6', [('Atlas Cargo', '$18,000'), ('Verda Robotics', '$61,000')]), ('Proposal', '#a855f7', [('Harbor &amp; Pine', '$126,500')]),
                           ('Won', '#16a34a', [('Northwind Health', '$84,000')])])),
    'renewals': ('Renewals', 'you see coming', 'Renewal dates on the record, with a brief and an alert for the owner weeks ahead.',
                 ui_list([(ico('Building'), 'Northwind Health', 'Renews Feb 1', tg('Brief ready', 'g')), (ico('Building'), 'Harbor &amp; Pine', 'Renews Feb 14, quiet 3 weeks', tg('At risk', 'r')),
                          (ico('Building'), 'Verda Robotics', 'Renews Mar 3', tg('Grow', 'b'))], 'Next 90 days')),
    'privacy': ('Every inbox', 'gets its own rule', 'Share everything, only that a conversation happened, or nothing. The rule holds for the whole team.',
                ui_menu([('Users', 'Everything', 'Full threads'), ('Clock', 'Only that it happened', 'Date and people'), ('Ban', 'Nothing', 'Private')], on=1, head='What the team sees')),
    'encrypt': ('Encrypted,', 'never used to train AI', 'Your data is encrypted at rest, and your emails and calls are never used to train AI models.',
                ui_list([(ico('Check'), 'Encrypted at rest', 'Sign-in tokens get a second layer, AES-256', ''), (ico('Ban'), 'Never used for training', 'Google\'s Limited Use rules apply', ''),
                         (ico('Trash'), 'Deleted when you leave', 'Any list exports to CSV first', '')])),
    'forms': ('Forms and lead ads', 'on one record', 'Website forms, webhooks and Facebook and Instagram lead ads create people with details filled in.',
              ui_list([(ico('Globe'), 'Website form', 'Book a demo', tg('14 today', 'g')), (f'<span class="ax-ico">{img("Facebook", 14)}</span>', 'Facebook lead ads', 'Spring webinar', tg('6 today', 'g')),
                       (f'<span class="ax-ico">{img("Instagram", 14)}</span>', 'Instagram lead ads', 'Product launch', tg('3 today', 'g')), (ico('Code'), 'Webhook', 'Partner referrals', tg('2 today', 'g'))], 'Lead sources')),
    'routing': ('The right owner,', 'right away', 'A workflow sets the owner, alerts them in Slack and sends the first email from their mailbox.',
                ui_flow([('Users', 'A lead arrives', 'Form, webhook or lead ad'), ('Briefcase', 'Set the owner', 'Round robin'), (f'<img src="/assets/logos/slack.svg" alt="" width="14" height="14">', 'Alert in Slack', '#inbound'),
                         ('Mail', 'First email', 'From the owner\'s mailbox')])),
    'forecast': ('A forecast', 'backed by quotes', 'Every stage change has the customer\'s words behind it, so the number holds up.',
                 ui_stats([('$84,000', 'commit'), ('$268,100', 'best case'), ('12', 'deals moved this week')])),
    'drafts': ('Follow-ups', 'in your voice', 'Otto drafts the reply from the whole account history. You review it and send it from your inbox.',
               ui_chat('Draft a reply to Amara about the security pack.', 'Here is a draft in your tone: <b>"Hi Amara, here is our security pack. I can walk your legal team through it on Thursday."</b>')),
    'views': ('Saved views', 'for every team', 'Tables or boards, filtered and sorted, saved for the people who open them every morning.',
              ui_list([(ico('Sliders'), 'My open deals', 'Board, by stage', ''), (ico('TableIcon'), 'Renewals this quarter', 'Table, by date', ''), (ico('FilterIcon'), 'New leads, no owner', 'Table, newest first', '')], 'Views')),
    'agencies': ('Every client', 'side by side', 'Clients, pitches and contacts in one workspace, with each client\'s history on its own record.',
                 ui_list([(ico('Building'), 'Harbor Dental', 'Retainer, monthly review Thursday', tg('Client', 'g')), (ico('Building'), 'Bluebird Travel', 'Rebrand pitch', tg('Pitch', 'p')),
                          (ico('Building'), 'Lindqvist Law', 'Website, first call', tg('First call', 'b'))], 'Clients and pitches')),
}

BENTO = {
    'home': ('w:capture', 'leads', 'workflow', 'ask', 'w:pipeline'),
    pros: ('w:data', 'signals', 'emails', 'lookalikes', 'w:workflow'),
    'product/outreach': ('w:workflow', 'mailboxes', 'deliver', 'linkedin', 'w:replies'),
    'product/agentic-crm': ('w:ask', 'approve', 'skills', 'merge', 'w:mcp'),
    'product/calls-email-intelligence': ('w:capture', 'brief', 'notes', 'meddicc', 'w:inbox'),
    'product/omniscience': ('w:capture', 'ask', 'undo', 'privacy', 'w:mcp'),
    'product/data-model': ('w:model', 'views', 'approve', 'merge', 'w:pipeline'),
    'product/clean-data': ('w:merge', 'emails', 'signals', 'undo', 'w:import'),
    'product/meetings': ('w:brief', 'notes', 'meddicc', 'approve', 'w:apps'),
    'product/email-sync': ('w:inbox', 'drafts', 'privacy', 'knowledge', 'w:capture'),
    'product/ask-otto': ('w:ask', 'skills', 'knowledge', 'approve', 'w:slack'),
    'product/find-leads': ('w:leads', 'data', 'lookalikes', 'emails', 'w:signals'),
    'product/skills': ('w:skills', 'knowledge', 'approve', 'workflow', 'w:ask'),
    'product/knowledge': ('w:knowledge', 'drafts', 'ask', 'skills', 'w:approve'),
    'product/workflows': ('w:workflow', 'routing', 'linkedin', 'replies', 'w:webhooks'),
    'integrations': ('w:apps', 'import', 'slack', 'mcp', 'w:api'),
    'product/whatsapp': ('w:whatsapp', 'capture', 'ask', 'privacy', 'w:apps'),
    'product/chrome-extension': ('w:extension', 'linkedin', 'emails', 'signals', 'w:leads'),
    'product/mcp': ('w:mcp', 'api', 'ask', 'undo', 'w:webhooks'),
    'developers': ('w:api', 'webhooks', 'mcp', 'model', 'w:import'),
    'for/founders': ('w:leads', 'brief', 'drafts', 'ask', 'w:pipeline'),
    'for/sales': ('w:brief', 'notes', 'approve', 'linkedin', 'w:forecast'),
    'for/marketing': ('w:lookalikes', 'forms', 'routing', 'data', 'w:views'),
    'for/customer-success': ('w:renewals', 'signals', 'ask', 'notes', 'w:capture'),
    'for/agencies': ('w:agencies', 'notes', 'drafts', 'privacy', 'w:pipeline'),
    'solutions/outbound': ('w:leads', 'mailboxes', 'deliver', 'linkedin', 'w:replies'),
    'solutions/inbound': ('w:forms', 'routing', 'merge', 'brief', 'w:inbox'),
    'solutions/expansion': ('w:renewals', 'signals', 'ask', 'notes', 'w:capture'),
    'security': ('w:encrypt', 'privacy', 'approve', 'undo', 'w:apps'),
}


def cards_for(slug):
    out = []
    for key in BENTO[slug]:
        size, key = (W, key[2:]) if key.startswith('w:') else (N, key)
        a, b, line, ui = CARDS[key]
        out.append((size, a, b, line, ui))
    return out


# ---------------------------------------------------------------- "Powering the world's best GTM teams": industries
# One tab per industry, shown on every landing page except the /for/ team pages (arrow.industries_html). Each tab: icon,
# industry, a short paragraph, three check lines, a pill link to the page that fits best and a scene with sample data
# for that kind of business. The workspaces and people are made up.
def ws(s, name):
    s.ws = name
    return s


def i_saas():
    s = ws(Scene('SaaS', cr('Opportunities', 'Trials and expansion')), 'Northwind')
    rows(s, [
        (face('theo', True), 'Theo Kim, Atlas Cargo', 'Trial day 2, invited 6 teammates', tag('Owner set', 'g')),
        (face('amara', True), 'Amara Okafor, Pallet Cloud', 'Trial day 9, asked about SSO', tag('Call booked', 'b'))], head='Trial signups this week', right='Routed by territory')
    say(s, 'On Tuesday\'s call <b>Verda Robotics</b> asked for 20 more seats. Here is an expansion deal for you to check.')
    fields(s, f'{ic("Handshake", "i14")}Verda Robotics, expansion', [
        ('Seats', '40 → 60', by_otto()),
        ('Amount', '$24,000 a year', '')], right='Waiting for you')
    acts(s, ['Create the deal', 'Edit'], press=True)
    return s


def i_agencies():
    s = ws(Scene('Agencies', cr('Pitches', 'Board')), 'Brightline Studio')
    raw(s, '<div class="fd-lanes">'
        '<div class="fd-lane" style="--c:#3b82f6"><span><i></i>First call</span><div class="fd-mini"><b>Bluebird Travel</b><small>Rebrand, $40,000</small></div></div>'
        '<div class="fd-lane" style="--c:#a855f7"><span><i></i>Pitch</span><div class="fd-mini"><b>Harbor Dental</b><small>Retainer, $9,000 a month</small></div></div>'
        '<div class="fd-lane" style="--c:#16a34a"><span><i></i>Signed</span><div class="fd-mini"><b>Pallet Cloud</b><small>Launch, $64,000</small></div></div>'
        '</div>', 'fd-pop')
    rows(s, [
        (ic_box('Building'), 'Harbor &amp; Pine', 'Retainer $12,000 a month, renews Feb 1', tag('Brief ready', 'g')),
        (ic_box('Building'), 'Verda Robotics', 'Retainer $7,500 a month, quiet for 3 weeks', tag('Check in', 'o'))], head='Retainers', right='Owner: Leo Brandt')
    say(s, '<b>Harbor Dental</b> pitches Thursday. Their last email asked about monthly reporting, so lead with it.')
    acts(s, ['Prep the pitch', 'Open Harbor Dental'])
    return s


def i_legal():
    s = ws(Scene('Legal', cr('Matters', 'Intake')), 'Carver &amp; Hale')
    rows(s, [
        (face('leo', True), 'Leo Brandt, lease dispute', 'Intake call, 18 minutes, summary ready', tag('New matter', 'b')),
        (face('rina', True), 'Rina Sato, company formation', 'Intake call, 26 minutes, summary ready', tag('Client', 'g'))], head='Intake calls today', right='Logged by Otto')
    say(s, 'Leo named the other party, <b>Atlas Cargo</b>. They are already in your CRM, linked to another client, so run your conflict check first.')
    fields(s, f'{ic("Briefcase", "i14")}New matter: Brandt lease dispute', [
        ('Other party', 'Atlas Cargo', tag('In CRM', 'o')),
        ('Next step', 'Conflict check, then engagement call', '')], right='Waiting for you')
    acts(s, ['Create the matter', 'Edit'], press=True)
    return s


def i_local():
    s = ws(Scene('Local services', cr('Workflows', 'Quote follow up')), 'Fernway Plumbing')
    flow(s, [
        ('Dollar', 'A quote is sent', 'Water heater, $2,400', True),
        ('Clock', 'Wait 2 days', 'Only if there is no reply', False),
        ('Chat', 'Send a text', 'Template: Quote check in, from the office number', False),
        ('Check', 'Add a call to the To do', 'For the office, if it stays quiet', False)])
    rows(s, [(ic_box('MapPin'), '7 Bay Road, leak repair', 'Quote sent Dec 15, text sent from your template', tag('Waiting', 'o'))], each=False)
    return s


def i_finance():
    s = ws(Scene('Financial services', cr('People', 'Client reviews')), 'Oakmont Wealth')
    rows(s, [
        (face('sam', True), 'Sam Patel, annual review', 'Jan 8, brief ready from 14 emails and 3 calls', tag('Ready', 'g')),
        (face('diego', True), 'Diego Ruiz, annual review', 'Jan 14, address may have changed', tag('Check', 'o'))], head='Reviews in January', right='Advisor: Leo Brandt')
    say(s, 'Notes from Diego\'s call keep to what he said, each line with its time in the recording. I add no advice.')
    fields(s, f'{ic("StickyNote", "i14")}Call notes: Diego Ruiz', [
        ('He said', 'Moved to Lisbon in October', '<span class="fd-by">12:04</span>'),
        ('Address', 'Update to Lisbon', by_otto())], right='Waiting for you')
    acts(s, ['Approve', 'Edit'], press=True)
    return s


def i_recruit():
    s = ws(Scene('Recruiting', cr('Otto', 'Find leads')), 'Tallis Talent')
    ask(s, 'Hey Otto, could you find me senior backend engineers in Berlin for the Pallet Cloud role?', 'sam')
    used(s, 3, 'search plan, people search, CRM check')
    table(s, ['Candidate', 'Now at', 'Fit'], [
        [who('MK', 'Mara Klein'), 'Verda Robotics', tag('Strong', 'g')],
        [who('JO', 'Jonas Ortmann'), 'Atlas Cargo', tag('Strong', 'g')],
        [who('LV', 'Lea Vogel'), 'Northwind Health', tag('Good', 'b')]], head='Pallet Cloud: senior backend engineer', right='Client role', hide=(1,))
    acts(s, ['Save 3 candidates', 'Change the search'], press=True)
    toast(s, 'Saved 3 candidates to People')
    return s


INDUSTRIES = [
    dict(icon='Cloud', name='SaaS', href='/product/prospecting/', more='See Prospecting',
         p='Describe your best customers and Otto brings back lookalike accounts with work emails. '
           'Every trial signup gets an owner and a first email from your templates, and Otto spots expansion on calls.',
         pts=['Lookalike accounts with work emails', 'Every trial signup routed to an owner', 'Expansion deals suggested from calls'], scene=i_saas()),
    dict(icon='Megaphone', name='Agencies', href='/for/agencies/', more='See Omniscient for agencies',
         p='Keep clients, pitches and retainers in one place. Otto preps each pitch from past emails and calls '
           'and drafts the recap after every client call, so anyone can step in when the account lead is out.',
         pts=['Pitches and retainers in your own stages', 'A recap draft after every client call', 'Private email stays private'], scene=i_agencies()),
    dict(icon='Scale', name='Legal', href='/product/calls-email-intelligence/', more='See Calls &amp; Email Intelligence',
         p='Intake calls and client emails land on the right matter by themselves. Otto summarizes each call, '
           'flags names already in your CRM before you take a matter on, and keeps every timeline current. He gives no legal advice.',
         pts=['Intake calls summarized on the matter', 'Names already in your CRM flagged at intake', 'A full timeline for every client'], scene=i_legal()),
    dict(icon='Wrench', name='Local services', href='/product/workflows/', more='See Workflows',
         p='Every call, quote and job sits on the customer\'s record. When a quote goes quiet, a workflow sends a follow-up text '
           'from your own templates and number, and the office gets a To do for the calls that matter.',
         pts=['Quotes and jobs on each customer', 'Follow-up texts from your own templates', 'Callbacks in the office To do'], scene=i_local()),
    dict(icon='Landmark', name='Financial services', href='/product/agentic-crm/', more='See Agentic CRM',
         p='Every client email, call and review sits in one record. Otto preps each review from the history and keeps '
           'call notes to what the client said, with the source. Nothing saves until an advisor clicks.',
         pts=['Review briefs from the full client history', 'Call notes with the source for each line', 'Changes saved only after a click'], scene=i_finance()),
    dict(icon='UserSearch', name='Recruiting', href='/product/outreach/', more='See Outreach',
         p='Track candidates next to the client roles you are filling. Otto finds people who match a role, emails go out '
           'from your own mailbox and templates, and LinkedIn steps land in your To do to send by hand.',
         pts=['Candidates matched to each client role', 'Email sequences from your own templates', 'LinkedIn steps in your To do'], scene=i_recruit()),
]
