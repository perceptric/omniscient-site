# What the /compare/<slug>/ pages say. compare.py turns it into pages.
# Facts about Omniscient: docs/omniscient-facts.md. Prices and plans of the others: docs/blog-prices.md, docs/blog-tool-facts.md
# and each post's log in docs/blog-claims/omniscient-vs-<slug>.json. When a price changes, change it here, on
# pages/compare.html and in the post.
#
# O: Omniscient's cell for a feature. L: the feature's name. M: the table of each page, in the groups of G. A row is
#   (key, their cell) or (name, Omniscient's cell, their cell). A cell starts with + every paid plan, ~ a bigger plan or an
#   add-on, - not included, = plain text.
# V: job | us, them or even | why. C: the plans of the price calculator ("ask each" and "ask team" give a box for a price).
# PAGES: the words of each page.

O=dict(
lead="+ A lead list on every plan, with 100 new contacts a month on Starter and 1,000 on Growth",
search="~ With the AI add-on, 25 to 500 people from one sentence",
signals="~ Companies that are hiring, on Growth. Job changes for saved people, from Starter",
visitors="~ On Growth, by company, with pages and visits",
lisave="+ Chrome extension, up to 10 people a click",
forms="+ Hosted or embedded, with lead assignment",
sync="+ Gmail, Outlook or IMAP, with 1 inbox for the team on Starter and 3 on Growth",
seq="+ Unlimited emails on both plans, 100 a day from a work mailbox by default",
li="~ 1 sender on Growth, and more at $50 a month each",
bulk="- Not included",
track="+ Opens, clicks and replies, with up to 3 versions of an email compared",
phone="- Not included. Aircall and Dialpad connect for lookups",
rec="- Not included. Notes come from the Meet, Zoom or Teams transcript",
notes="~ With the AI add-on, for Meet, Zoom and Teams",
brief="~ With the AI add-on, up to a day ahead",
ask="~ Ask Otto, at $20 a month for each person who uses it",
upd="~ With the AI add-on, each with the customer's own words",
write="~ With the AI add-on, using your prices and tone",
cred="= 1,000 a month for each person with the AI add-on",
mcp="+ MCP server with 80+ tools, for Claude, ChatGPT and Cursor",
board="+ On every plan, free included",
fc="+ By rep or team, for each month or quarter",
obj="+ Up to 50, on every plan",
wf="+ Up to 50 steps in each one",
rep="+ Outreach reports on both plans. Reports from a question need the AI add-on",
recs="= 500,000 on both paid plans",
sso="+ On both paid plans, with SCIM",
audit="+ On both paid plans",
api="+ REST API and webhooks on both paid plans",
move="= Imports from HubSpot, Salesforce, Attio, Pipedrive and CSV files",
price="= One price for the whole team, $19 or $69 a month",
users="= Unlimited on both paid plans",
free="= The CRM, the Chrome extension and 25 contacts",
trial="= 14 days, starting when you add a card to connect an inbox",
bill="= Monthly",
)
L=dict(lead="New leads",search="Lead search in plain words",signals="Buying signals",visitors="Website visitors",lisave="Saving people from LinkedIn",forms="Website forms",
sync="Email sync",seq="Automatic follow-ups",li="LinkedIn steps",bulk="Newsletters and group email",track="Open and click tracking",phone="Built-in phone",rec="Call recording",notes="Meeting notes",brief="Meeting briefs",
ask="AI assistant",upd="Suggested deal updates",write="AI email writing",cred="AI credits",mcp="Claude and ChatGPT",board="Pipeline board",fc="Sales forecast",obj="Custom objects",wf="Workflows",rep="Reports",recs="Records",sso="Single sign-on",audit="Audit logs and field permissions",api="API",move="Moving your data",price="How you pay",users="Users",free="Free plan",trial="Free trial",bill="Billing")
G=["Finding customers","Email and outreach","Calls and meetings","AI","Pipeline and reports","Security, setup and price"]
# rows: key -> cell, or (label, omniscient, other)
M={}
M['attio']=[
 [("lead","= Fills in details for the people and companies you have"),
  ("Filling in missing details","+ Work emails and details, using your monthly contacts","+ Automatic for companies and people on both Plus and Pro")],
 [("sync","+ 1 account a user on Plus, 2 on Pro"),("seq","~ Sequences from Pro"),("bulk","+ Up to 50 people at once"),
  ("Emails you can send","= Unlimited in the month","= 1,000 a user each month on Plus, unlimited on Pro"),
  ("Email privacy","+ Each mailbox owner picks what teammates see","~ By person or record, from Pro")],
 [("rec","~ Call intelligence, from Pro"),("notes","~ Call intelligence, from Pro")],
 [("ask","+ Ask Attio, free plan included"),("cred","= 1,000 a user on Plus and 3,000 on Pro for Ask Attio, plus a shared balance for workflows"),("mcp","+ MCP server on every plan")],
 [("board","+ Kanban boards with the fields you choose"),("obj","~ From Pro, with up to 12 objects in all"),("wf","+ On every plan, run on workspace credits"),("rep","+ 15 on Plus, 100 on Pro"),("recs","= 250,000 on Plus, 1 million on Pro")],
 [("sso","~ A $30 add-on for each Pro seat, or included in Ultra"),("audit","~ Audit logs are in the same Pro add-on, or in Ultra"),("api","+ API, webhooks and an App SDK on every plan"),
  ("price","= $40 or $100 with the first user, then $35 or $79 a user"),("users","= Up to 10 on Plus, no limit on Pro"),("free","= Up to 3 users and 50,000 records"),("trial","= 14 days of Pro"),("bill","= Yearly, or monthly for more")],
]
M['hubspot']=[
 [("lead","+ A prospecting agent, at 100 credits a lead"),("signals","+ Intent signals, from Starter"),("forms","+ Forms and live chat, on the free CRM too")],
 [("sync","+ Each user can connect their own inbox"),("seq","~ Sequences from Professional, up to 500 emails a user each day"),("li","~ In sequences from Professional, with a Sales Navigator subscription"),
  ("bulk","~ In Marketing Hub"),("track","+ A notification when someone opens your email")],
 [("phone","+ 500 minutes a month on Starter, 3,000 on Professional"),("notes","+ AI notetaker from Starter. From April 2027, Starter includes 5 transcribed meetings a seat each month"),("brief","+ Breeze prepares you for calls")],
 [("ask","+ Breeze Assistant, on the free CRM too"),("upd","~ Deal Progression, in beta, from Professional"),("cred","= 500, 3,000 or 5,000 HubSpot Credits a month by plan")],
 [("board","+ Up to 15 pipelines on Starter, 100 on Professional"),("fc","~ From Professional"),("wf","+ Up to 50 on Starter, 300 on Professional"),
  ("Custom reports","~ From a question, with the AI add-on","~ Up to 100, from Professional"),
  ("Connected apps","= About 100","= Over 2,000")],
 [("price","= $20 a seat on Starter, $90 to $100 on Professional"),("Onboarding fee","= None","= $1,500 once on Professional, $3,500 on Enterprise"),
  ("People who only look things up","= No extra charge","= Free view-only seats on paid plans"),("free","= 2 users and 1,000 contacts"),("trial","= A free plan instead"),
  ("bill","= Monthly or yearly")],
]
M['salesforce']=[
 [("lead","~ Agentforce for Sales, from $150 a user on top of Core")],
 [("sync","+ Gmail and Outlook on every plan, with automatic sync on Starter Suite"),
  ("Marketing and service tools","- Not included","+ Both are in Starter Suite")],
 [("notes","+ Video call transcripts and summaries, from Starter Suite")],
 [("ask","+ Agentforce Coworker, from Starter Suite"),
  ("Deal scoring and call insights","~ Deals scored on MEDDPICC, BANT or SPICED, with the AI add-on","~ From Core, at $195 a user"),
  ("cred","= 500,000 Flex Credits for the company on Core"),("mcp","= Works from ChatGPT, Claude, Slack and Teams")],
 [("board","+ On every plan"),("fc","~ From Pro Suite, at $100 a user"),("obj","~ From Pro Suite"),("wf","~ Flow Builder from Pro Suite, with 5 flows for the company"),
  ("Approvals","= Fields that must be filled in before a deal moves on","~ Approval processes, from Core"),
  ("Quotes","= Products, quantities and discounts on a deal","~ From Pro Suite"),
  ("Commissions and territory maps","- Not included","~ On Max")],
 [("Setup","= Ready on day one, no admin needed","= Shaped by an admin or a partner"),("api","~ $25 more a user on Pro Suite"),("Apps","= About 100","= Thousands of apps and agents on AgentExchange"),
  ("price","= $25 a user on Starter Suite, $100 on Pro Suite, $195 on Core"),("free","= Free Suite, for up to 2 users"),("trial","= 30 days, no credit card"),("bill","= Monthly or yearly on Starter Suite, yearly from Pro Suite")],
]
M['pipedrive']=[
 [("lead","~ Prospector, in LeadBooster from Premium"),("forms","~ Web forms, live chat and a chatbot, from Premium")],
 [("sync","~ From Growth, with 1 account a user, then 3 on Premium"),("seq","~ From Growth, with 5 sequences for the company, then 25 on Premium"),("bulk","~ Campaigns, a paid add-on")],
 [("rec","+ Pipedrive Nova, on every plan"),("notes","+ Pipedrive Nova, on every plan"),("brief","+ Pipedrive Nova, on every plan")],
 [("ask","+ Sales Assistant, in beta, on every plan"),("upd","+ Nova drafts updates after a call, on every plan"),("write","~ From Premium"),("mcp","= It has an MCP server")],
 [("board","+ On every plan"),("fc","~ From Growth, by stage"),("wf","~ From Growth, with 50 for the company, then 150 on Premium"),("rep","+ On every plan, with AI report creation"),
  ("How much it holds","= 500,000 records on both paid plans","= Unlimited contacts. 2,500 leads and deals a seat on Lite, 5,000 on Growth")],
 [("price","= For each user. <a href=\"https://www.pipedrive.com/en/pricing\">See Pipedrive's pricing</a>"),("trial","= 14 days, no credit card")],
]
M['close']=[
 [("lead","= You bring a list, and AI fills in the details"),("forms","= Website forms")],
 [("sync","+ On every plan"),("seq","~ Workflows from Growth, at $99 a user"),("bulk","~ Bulk email from Growth")],
 [("phone","+ On every plan, with calls billed on top"),("Dialers","- Not included","~ Power Dialer on Growth, Predictive Dialer on Scale"),("Texting","- Not included","+ On every plan, billed by use"),
  ("notes","+ AI Notetaker, on every plan"),("Notes from phone calls","= Upload a recording of up to 500 MB","~ Call Assistant, at $50 a month plus $0.02 a minute")],
 [("ask","+ Chloe, on every plan"),("upd","~ Auto Updates, from Growth"),("cred","= 1,000 a user each month on Essentials, 1,500 on Growth"),("mcp","+ MCP on every plan")],
 [("recs","= Unlimited leads from Essentials, 10,000 on Solo")],
 [("move","= Close's team moves standard data from other CRMs for free"),("price","= $35, $99 or $139 a user. Solo is $9 for one person"),
  ("Mixing plans","= One plan for the team, and the AI only for the people who use it","= Everyone is on the same plan"),("free","= No free plan"),("trial","= 14 days, no credit card"),("bill","= Yearly, or monthly for more")],
]
M['copper']=[
 [("lead","= Fills in details for people you add"),("lisave","+ One person at a time, in one click")],
 [("sync","+ Gmail, on every plan"),("Outlook","+ Outlook and Microsoft 365","= Made for Google Workspace"),
  ("A panel inside Gmail","+ Chrome extension, free plan included","+ Chrome extension, on every plan"),
  ("seq","~ Email series, on Business"),("bulk","~ Bulk email from Professional"),("track","~ Opens from Professional, clicks on Business")],
 [("phone","~ JustCall and RingCentral connect from Professional")],
 [("write","~ From Professional"),],
 [("Sales tracking","+ Won, lost and stage totals on every plan","~ From Professional"),("wf","~ From Professional"),("rep","~ From Professional, with custom reports on Business"),
  ("Client projects","= An agency setup with status, health and due date, and no task planning","+ On every plan, with tasks"),
  ("recs","= 2,500 contacts on Basic, 15,000 on Professional, no limit on Business")],
 [("sso","~ Okta, on Business"),("api","~ From Professional"),("price","= $23, $59 or $99 a seat"),("free","= No free plan"),("trial","= 14 days, no credit card"),("bill","= Yearly, or monthly for more")],
]
M['folk']=[
 [("lead","= You find people, and folk saves them"),("lisave","+ folkX, in one click, on every plan")],
 [("sync","+ 1 account a person on Standard, 5 on Premium"),("WhatsApp","+ One WhatsApp Business number for the team","+ On every plan. It counts as one synced account"),
  ("seq","~ Sequences from Premium"),("li","= Message templates for LinkedIn"),("bulk","+ Group emails on every plan"),("track","+ Opens, clicks and replies")],
 [("Phone call recording","- Not included","+ From the mobile app, on every plan")],
 [("ask","+ Research, Follow-up and Recap assistants"),("AI limits","= 1,000 credits a month for each person with the AI add-on","= 2,000 AI fields a month on Standard, 5,000 on Premium"),("mcp","+ MCP on every plan")],
 [("Boards","+ Boards of deals, on every plan","+ Boards of contacts, on every plan"),("Deals","+ On every plan, free included","~ From Premium"),("obj","~ From Premium"),("rep","~ Dashboards from Premium"),
  ("Contact history","= Up to 1 year of past email, then everything new","= Last 30 interactions on Standard, all of it from Premium"),("recs","= Unlimited contacts")],
 [("Hiding sensitive emails","+ Each mailbox owner picks what teammates see","~ On Enterprise"),("sso","- Sign in with Google or email"),("api","~ From Premium, with Zapier and Make"),
  ("move","= folk's team does it for you, from Premium"),("price","= $24, $48 or from $80 a user"),("free","= No free plan"),("trial","= 14 days, no credit card"),("bill","= Yearly, or monthly for more")],
]
M['day-ai']=[
 [("lead","~ Brand-new companies on Super, at $800 a month"),("People at a company you name","+ From the Chrome extension, on every plan","~ On Executive, at $200 a month")],
 [("sync","+ Gmail and calendar, for free teammates too"),("seq","~ From Professional"),("Outreach to your own list","+ On both paid plans","~ On Executive")],
 [("rec","+ For every teammate, with clips"),("notes","+ For every teammate")],
 [("Memory","+ Emails, meetings, calls and notes","+ Emails, calendar, meetings and Slack"),("Agents","= One for the whole team, plus 2 that find leads, with the AI add-on","= One or more for each person, each with its own job"),
  ("Work on a schedule","= Workflows, lead agents and a morning digest","+ 2 skill slots on Turbo, 5 on Professional, 10 on Executive"),("mcp","+ Claude, Cursor and Claude Code")],
 [("Pipeline","+ A board on every plan, free included","~ From Professional")],
 [("Working beside another CRM","- One-time imports, with no ongoing sync","+ Agents read and update Salesforce and HubSpot"),
  ("price","= For each agent: $24, $60, $200 or $800 a month"),("Teammates","= Unlimited on both paid plans","= Free, once you have a Professional agent or higher"),("bill","= Prices shown are for a year paid upfront")],
]
M['lightfield']=[
 [("lead","+ Prospecting and list building"),("signals","+ New executives, job changes, team growth, tech changes and funding"),("Scoring","= A fit score out of 100 for each person","+ A score for each target account")],
 [("sync","+ For everyone with a capture seat"),("Slack conversations","- Not captured. Slack gets a daily digest","+ Captured"),("seq","+ Email sequences"),("li","+ LinkedIn sequences")],
 [("rec","+ With a capture seat"),("notes","+ With a capture seat"),("brief","+ Meeting prep")],
 [("ask","+ Chat, for viewer seats too"),("upd","+ With a capture seat"),("cred","= One pool for the year, with a hard cap if you want one")],
 [("rep","+ Dashboards and reporting"),("wf","+ Described in plain words, or built step by step"),("recs","= Up to 750,000 on Growth")],
 [("audit","~ On Enterprise, for 21 seats or more"),("Working beside another CRM","- One-time imports, with no ongoing sync","~ Two-way sync, on Enterprise"),
  ("move","= Its team and an AI agent move it for you"),("price","= A quote from sales"),("Adding a person","= No extra charge, or $20 a month with the AI","= $200 a month for a capture seat beyond your plan"),
  ("trial","= Starts with a demo"),("bill","= Yearly")],
]
M['monaco']=[
 [("lead","+ Your whole market, built and scored for you"),("signals","+ Job posts, tech stack, website visitors and demo requests")],
 [("seq","+ Sequences, ready to send"),("Who picks the people","= Your team, or an agent that adds new leads to a workflow","= Autopilot, inside limits you set")],
 [("rec","+ Built in"),("notes","+ Meetings captured and summed up")],
 [("ask","+ Ask Monaco"),("Deal updates","~ Suggested, with the AI add-on and the customer's own words","+ Made for you, with risky deals flagged")],
 [("board","+ In the same place as outreach")],
 [("Help from a person","- You run it yourself","+ An account executive helps you build and run it"),("price","= $10,000 upfront in credits, then monthly for what you use"),
  ("users","= Unlimited"),("Next month's bill","= The same each month","= Depends on your market and how much you send"),("trial","= Starts with a demo")],
]
V={}
V['attio']="""Finding new customers | us | A lead list with work emails comes with every plan
Following up by email | us | Automatic follow-ups start at $19 for the team, and on Pro in Attio
Emailing a whole list | them | Bulk send reaches up to 50 people at once
Shaping your own CRM | even | Attio is more flexible, and Omniscient has custom objects on every plan
Call recording | them | Attio records the call itself, from Pro
Keeping deals current | us | Each suggested change comes with the customer's words
AI on a free plan | them | Ask Attio is there from day one
Price for a growing team | us | From five people on, it costs less than Plus, AI agent included"""
V['hubspot']="""Finding new customers | us | 1,000 new contacts a month on Growth, next to 30 leads from Professional's credits
Following up by email | us | On both paid plans, with no onboarding fee
Newsletters and landing pages | them | Marketing Hub shares one database with sales
Selling by phone | them | Calling minutes come with every paid plan
Keeping deals current | us | Changes are suggested from emails and calls, with the quote
AI at no cost | them | Breeze Assistant is on the free CRM
Everyone's inbox connected | them | Each user can connect their own, while Omniscient Growth connects 3
Price with a forecast | us | $19 for the team, next to $90 to $100 a seat"""
V['salesforce']="""Finding new customers | us | A lead list on every plan, next to an add-on from $150 a user
Complex rules and approvals | them | An admin can build almost any process
Getting started without an admin | us | Connect an inbox, pick an industry and import your deals
Service and marketing in one place | them | Both are in Starter Suite
AI and call summaries at a low price | them | Starter Suite has both, at $25 a user
A sales forecast | us | From $19 for the team, next to $100 a user
Automations | us | Workflows start on the first plan, with up to 50 steps
Room for a very large company | them | Territories, commissions and planning are on Max"""
V['pipedrive']="""Finding new customers | us | A lead list on every plan, next to Premium in Pipedrive
Learning it quickly | them | One clear board, the same on every plan
Email sync on the first plan | us | Starter connects 1 inbox. Lite has no email sync
Everyone's inbox connected | them | One for each user from Growth, while Omniscient's Growth connects 3
Call notes on the first plan | them | Nova is on every plan
Following up by email | us | Unlimited emails on both paid plans, next to 5 sequences for the company on Growth
Newsletters | them | Campaigns is a paid add-on
Updates from written emails | us | Otto reads the thread as well as the call"""
V['close']="""Finding new customers | us | A lead list with work emails comes with every plan
Selling by phone | them | Calling on every plan, and dialers on the bigger ones
Texting customers | them | It works from the same lead page
Meeting notes at a low price | them | The AI Notetaker is on every plan, from $9
Following up by email | us | From $19 for the team, next to $99 a user
Keeping deals current | even | Close has Auto Updates on Growth, and Omniscient adds the customer's words
Working alone on a budget | them | Solo is $9 a month, billed yearly
Price for a team of six with follow-ups | us | $189 a month with the AI for everyone, next to $594"""
V['copper']="""Finding new clients | us | A lead list with work emails comes with every plan
Working inside Gmail | them | The whole CRM sits next to your inbox
Teams on Outlook | us | It connects to Gmail, Outlook and IMAP
Running client projects | them | Projects and tasks are on every plan
Tracking won and lost deals | us | On every plan, next to Professional in Copper
Emailing past clients together | them | Bulk email starts on Professional
Following up by email | us | On both paid plans, next to Business in Copper
Looking up what a client said | us | Ask Otto, and the answer comes with its source"""
V['folk']="""Finding people you don't know yet | us | A lead list with work emails comes with every plan
Keeping up with your network | them | LinkedIn, WhatsApp and email on one contact
Emailing a group | them | Group emails are on every plan
Following up by email | us | On both paid plans, next to Premium in folk
Tracking deals | us | On every plan, next to Premium in folk
Recording phone calls | them | From the mobile app, on every plan
AI without an add-on | them | Small assistants come with Standard
Price for three people or more with deals | us | Growth with the AI for everyone costs less than Premium"""
V['day-ai']="""Finding new companies | us | On every plan, next to $800 a month on Day AI
Remembering everyone's meetings | them | Free teammates are covered too
Price when one person sells | them | One $60 agent covers a whole team
Outreach to your own list | us | From $19 for the team, next to a $200 agent
Designing agents for each job | them | Every agent has its own skills and permissions
Starting on day one | us | One agent with ready-made skills
Keeping Salesforce or HubSpot | them | Its agents work on top of both
Checking an answer | us | Each fact keeps the customer's own words"""
V['lightfield']="""Starting this week | us | Sign up free and connect an inbox
Help with moving an old CRM | them | Its team and an AI agent do the move
Finding people without a list | us | Describe the buyer, on every plan
Ranking a list you have | them | Every account gets a score and buying signals
Asking the AI about a customer | even | Both answer from your emails and calls
Call recording | them | Recording and transcripts are built in
A price you can see | us | $19 or $69 a month, listed on the website
Adding one more seller | us | $20 a month with the AI, next to $200 for a capture seat"""
V['monaco']="""Starting small | us | Free to start, then $19 or $69 a month for the team
Help from an experienced seller | them | An account executive works with you
A full map of your market | them | Built and scored before you begin
Choosing each list yourself | us | Describe the buyer and pick 25 to 500 people
Outreach that runs itself | them | Autopilot picks the people and the timing
Knowing next month's bill | us | It's the same price each month
Call recording | them | It's built in
Checking why a deal changed | us | Each suggestion shows the customer's words"""
US=["us: Starter | $19 base, $20 agent | 1 connected inbox, 100 new contacts a month, follow-ups and a forecast",
    "us: Growth | $69 base, $20 agent | 3 connected inboxes, 1,000 new contacts a month and LinkedIn steps"]
NOTE="Omniscient's prices are monthly, and the AI agent is $20 for each person who uses it."
C={
'attio':["them: Plus | $40 base, $35 each, 1 included, up to 10 | Bulk email and 15 reports","them: Pro | $100 base, $79 each, 1 included | Sequences, call recording and custom objects","note: Attio's prices are for yearly billing. "+NOTE],
'hubspot':["them: Starter | $20 each | Calling, a notetaker and 500 credits a month","them: Professional | $90 each, $1,500 once | Sequences, a forecast and 3,000 credits a month","them: Enterprise | $150 each, $3,500 once | 12,000 calling minutes and 5,000 credits a month","note: Year one includes HubSpot's onboarding fee. Starter is at its $20 list price, and HubSpot showed new customers $7 a seat on January 2, 2027. Professional is at its lowest price. "+NOTE],
'salesforce':["them: Starter Suite | $25 each | An AI assistant and call summaries","them: Pro Suite | $100 each | Quotes, a forecast and 5 flows","them: Core | $195 each | Deal scoring, call insights and approvals","note: Pro Suite and Core are billed yearly. "+NOTE],
'close':["them: Solo | $9 base, up to 1 | Calling, texting and the AI Notetaker","them: Essentials | $35 each | Calling and texting, dialed by hand","them: Growth | $99 each | Power Dialer and automatic follow-ups","them: Scale | $139 each | Predictive Dialer and live coaching","note: Close's prices are for yearly billing, with calls, texts and phone numbers on top. "+NOTE],
'copper':["them: Basic | $23 each | Contacts and projects, without sales tracking","them: Professional | $59 each | Sales tracking, workflows and bulk email","them: Business | $99 each | Email series and custom reports","note: Copper's prices are for yearly billing, before tax. "+NOTE],
'folk':["them: Standard | $24 each | Contact boards, group emails and AI assistants","them: Premium | $48 each | Deals, sequences and dashboards","them: Enterprise | $80 each | Group permissions and a dedicated manager","note: folk's prices are for yearly billing, and Enterprise starts at the price used here. "+NOTE],
'day-ai':["agents: People who need an AI agent","them: Professional | $60 agent | Pipeline work, sequences and 5 skill slots","them: Executive | $200 agent | Campaigns from your own lists and people at companies you name","them: Super | $800 agent | Finds brand-new companies","note: Day AI's prices are for a year paid upfront, with one agent for each person who needs one and free teammates. "+NOTE],
'pipedrive':["them: (your price) | ask each | The price for your currency and billing period","note: Pipedrive's price depends on your currency and billing period, so add the one you see on <a href=\"https://www.pipedrive.com/en/pricing\">its pricing page</a>. "+NOTE],
'lightfield':["them: (your quote) | ask team | Divide the yearly total by 12","note: Lightfield gives its prices on a sales call, so add your quote when you have it. "+NOTE],
}

# lead lists, deals, and so on: the product pictures, as (page, number of its card)
PICS=dict(search=("product/find-leads",0),similar=("product/find-leads",1),checked=("product/find-leads",2),signals=("product/find-leads",3),
deals=("product/agentic-crm",0),skills=("product/agentic-crm",1),follow=("product/prospecting",3),drafts=("product/email-sync",0),notes=("product/calls-email-intelligence",1),
facts=("product/calls-email-intelligence",2),brief=("product/calls-email-intelligence",0),said=("product/knowledge",1),board=("product/data-model",3),linkedin=("product/outreach",2),replies=("product/outreach",3),merge=("product/agentic-crm",2),waiting=("product/calls-email-intelligence",3))
# glance: label, Omniscient, the other. gains: picture, heading, text. move: one-click importer, or a CSV file.
PAGES=dict(
hubspot=dict(name="HubSpot",domain="hubspot.com",screen="people",
 title="HubSpot Alternative for Growing Sales Teams",desc="Compare Omniscient and HubSpot on leads, email follow-ups, AI and price. See every feature side by side and work out the price for your team.",
 h1="Find and win customers at one price for the team",lead="Get new leads, email follow-ups and a sales forecast from $19 a month. See how Omniscient compares with HubSpot Sales Hub, feature by feature.",
 glance=[("Email follow-ups, five people","$19 a month","$450 a month"),("New people to contact","1,000 a month on Growth","30 from Professional's credits"),("Sales forecast","From Starter","From Professional"),("Onboarding fee","None","$1,500 once")],
 gains=[("search","Fill your pipeline every month","Describe who you sell to and get people with work emails. Growth comes with 1,000 new contacts a month."),("follow","Follow up from the first plan","Build a workflow that emails people from your own inbox and stops when they reply. It's in both paid plans."),("deals","Deals that keep up with your calls","Otto reads your emails and calls, and suggests the new stage or amount with the customer's words beside it.")],
 good="Yes, if you want new leads, email follow-ups and a forecast at one price for the team. HubSpot is the better fit if sales and marketing share one database, or if your team sells by phone.",
 cost="Omniscient Starter is $19 a month for all five, or $119 if everyone uses the AI agent. HubSpot Starter is $100 a month at its list price, and Professional, where sequences and the forecast begin, is at least $450 a month plus $1,500 once.",move=True),
salesforce=dict(name="Salesforce",domain="salesforce.com",screen="deals",
 title="Salesforce Alternative for Small Sales Teams",desc="Compare Omniscient and Salesforce on setup, leads, AI, forecasting and price. See every feature side by side and work out the price for your team.",
 h1="A CRM your team can use this week",lead="Connect your inbox, pick your industry and bring in your deals. See how Omniscient compares with Salesforce, feature by feature.",
 glance=[("A sales forecast, five people","$19 a month","$500 a month"),("Setup","Ready without an admin","Shaped by an admin or a partner"),("Lead finding","A lead list on every plan","An add-on, from $150 a user"),("Automation","On every paid plan","From Pro Suite, with 5 flows")],
 gains=[("board","Your pipeline on day one","Pick your industry and the stages, fields and views are ready. Move things around whenever you like."),("search","New buyers on every plan","Describe the companies and people you sell to, and get a list with work emails."),("deals","Less typing after every call","Otto suggests the new stage, amount or next step, with the customer's words beside each change.")],
 good="Yes, if you want to start quickly and run the CRM yourself. Salesforce is the better fit if you have an admin and a process with many rules, approvals and territories.",
 cost="Omniscient Starter is $19 a month for all five, or $119 if everyone uses the AI agent. Salesforce Starter Suite is $125 a month, and Pro Suite, where the forecast begins, is $500 a month on yearly billing.",move=True),
pipedrive=dict(name="Pipedrive",domain="pipedrive.com",screen="deals",
 title="Pipedrive Alternative With a Built-In Lead List",desc="Compare Omniscient and Pipedrive on leads, email sync, AI, pipelines and plans. See every feature side by side and find the one that fits your team.",
 h1="A clear pipeline, with new leads to fill it",lead="Get a simple board, a lead list on every plan and deal updates from your emails and calls. See how Omniscient compares with Pipedrive, feature by feature.",
 glance=[("Lead finding","A lead list on every plan","From Premium"),("Email sync","From the first paid plan","From Growth"),("Follow-up emails","Unlimited emails","5 sequences for the company on Growth"),("How you pay","One price for the team","For each user")],
 gains=[("board","A board you can read at a glance","See every deal by stage, with totals for each one. The board is on every plan, free included."),("search","Fill the first column yourself","Describe your buyer and get people with work emails, ready to contact."),("deals","Cards that stay up to date","Otto reads the email thread as well as the call, then suggests what to change on the deal.")],
 good="Yes, if you want leads, email sync and follow-ups from the first paid plan. Pipedrive is the better fit if every user needs their own inbox connected, or if you want call notes on its first plan.",
 cost="Omniscient Starter is $19 a month for all five and Growth is $69. With the AI agent for everyone, that's $119 or $169. Pipedrive charges for each user, and its price depends on your currency and billing period, so check its pricing page and multiply by five.",move=True),
attio=dict(name="Attio",domain="attio.com",screen="people",
 title="Attio Alternative That Finds Your Next Customers",desc="Compare Omniscient and Attio on leads, sequences, AI, custom objects and price. See every feature side by side and work out the price for your team.",
 h1="A modern CRM that brings you new customers",lead="Get a lead list, follow-ups and custom objects from the first plan. See how Omniscient compares with Attio, feature by feature.",
 glance=[("Email follow-ups, five people","$19 a month","$416 a month"),("New people to contact","A lead list on every plan","Details for records you have"),("Custom objects","Up to 50, on every plan","Up to 12, from Pro"),("Single sign-on","On both paid plans","$30 more a seat on Pro")],
 gains=[("similar","Meet more companies like your best ones","Pick a customer you love and find others like it, then add the right people in one step."),("follow","Follow-ups from $19 a month","Send a series of emails from your own inbox. It stops when someone replies."),("board","Shape it around your business","Add up to 50 custom objects, with your own fields and views, on every plan.")],
 good="Yes, if you want new customers and follow-ups without a long setup. Attio is the better fit if your leads already come to you and you'd enjoy designing the CRM in detail.",
 cost="Omniscient Starter is $19 a month for all five, or $119 if everyone uses the AI agent. On yearly billing, Attio Plus is $180 a month, and Pro, where sequences begin, is $416.",move=True),
close=dict(name="Close",domain="close.com",screen="emails",
 title="Close Alternative for Teams That Sell by Email",desc="Compare Omniscient and Close on leads, email, calling, meeting notes and price. See every feature side by side and work out the price for your team.",
 h1="Sell through email and meetings, with new leads included",lead="Find buyers, follow up from your own inbox and keep every deal current. See how Omniscient compares with Close, feature by feature.",
 glance=[("Email follow-ups, five people","$19 a month","$495 a month"),("New people to contact","A lead list on every plan","You bring the list"),("Free plan","Yes, with 25 contacts","A 14-day trial"),("Mixing what people use","AI only for those who need it","One plan for everyone")],
 gains=[("search","Start with people to contact","Describe your buyer and get a list with work emails, so your week begins with someone to write to."),("replies","Every reply in one list","See who answered and what they said, then write back from the same place."),("notes","Meeting notes, ready when you hang up","Otto writes the summary and next steps from Zoom, Meet and Teams, then suggests what to change on the deal.")],
 good="Yes, if most of your selling happens in emails and meetings. Close is the better fit if your team sells by phone, because calling and texting are built in and its bigger plans have dialers.",
 cost="Omniscient Starter is $19 a month for all five, or $119 if everyone uses the AI agent. On yearly billing, Close Essentials is $175 a month, and Growth, where automatic follow-ups begin, is $495. Calls and texts are billed on top.",move=False),
copper=dict(name="Copper",domain="copper.com",screen="emails",
 title="Copper Alternative for Gmail and Outlook Teams",desc="Compare Omniscient and Copper on leads, email, sales tracking, projects and price. See every feature side by side and work out the price for your team.",
 h1="Win new clients from the inbox you already use",lead="Find new clients, follow up by email and track every deal, in Gmail or Outlook. See how Omniscient compares with Copper, feature by feature.",
 glance=[("Email follow-ups, five people","$19 a month","$495 a month"),("New people to contact","A lead list on every plan","Details for people you add"),("Won and lost deals","On every plan","From Professional"),("Works with","Gmail, Outlook and IMAP","Google Workspace")],
 gains=[("search","Meet clients beyond your network","Describe the clients you want and get people with work emails, on every plan."),("waiting","Know who's waiting for you","Emails that need a reply rise to the top, so your clients hear back sooner."),("said","Look up what a client said","Ask Otto about any client and get the answer with the email or call it came from.")],
 good="Yes, if you want new clients, or if your team uses Outlook. Copper is the better fit if you work in Gmail all day and run client projects with tasks in the same tool.",
 cost="Omniscient Starter is $19 a month for all five, or $119 if everyone uses the AI agent. On yearly billing, Copper Basic is $115 a month, Professional is $295 and Business, where the email series begins, is $495.",move=False),
folk=dict(name="folk",domain="folk.app",screen="people",
 title="folk Alternative for Teams That Need New Buyers",desc="Compare Omniscient and folk on leads, follow-ups, deals, LinkedIn and price. See every feature side by side and work out the price for your team.",
 h1="Grow past the people you already know",lead="Find new buyers, follow up by email and track deals on every plan. See how Omniscient compares with folk, feature by feature.",
 glance=[("Email follow-ups, five people","$19 a month","$240 a month"),("New people to contact","A lead list on every plan","You find them, folk saves them"),("Deals","On every plan","From Premium"),("Single sign-on","On both paid plans","Google or email sign-in")],
 gains=[("search","Meet people outside your network","Describe your buyer and get a list with work emails, even if you've never spoken."),("linkedin","Email and LinkedIn in one workflow","On Growth, mix connection requests and messages with your follow-up emails."),("board","Deals on every plan","Move each deal from first chat to closed on a simple board, even on the free plan.")],
 good="Yes, if you need to meet new buyers and track deals. folk is the better fit if your business runs on people you already know and you keep in touch on LinkedIn and WhatsApp.",
 cost="Omniscient Starter is $19 a month for all five, or $119 if everyone uses the AI agent. On yearly billing, folk Standard is $120 a month, and Premium, where sequences and deals begin, is $240.",move=False),
**{"day-ai":dict(name="Day AI",domain="day.ai",screen="ask",
 title="Day AI Alternative With Leads on Every Plan",desc="Compare Omniscient and Day AI on leads, memory, agents, outreach and price. See every feature side by side and work out the price for your team.",
 h1="An AI CRM that finds customers and remembers them",lead="Get new leads, outreach and a shared memory of every conversation, at one price for the team. See how Omniscient compares with Day AI, feature by feature.",
 glance=[("Finding new companies","On every plan","On Super, at $800 an agent"),("Outreach to your own list","$19 a month for the team","A $200 agent a month"),("Pipeline board","On every plan","From Professional"),("How you pay","One price for the team","For each agent")],
 gains=[("search","New buyers from day one","Describe your buyer and get people with work emails. There's a lead list on every plan."),("said","Ask, and see where it came from","Otto answers questions about any customer, with the email or call behind each answer."),("skills","Ready-made skills for daily jobs","Prepare for a meeting, research an account or review your pipeline without designing an agent first.")],
 good="Yes, if most of your team sells and you need new buyers every month. Day AI is the better fit if one person sells and everyone else needs meeting notes, or if you want agents on top of Salesforce or HubSpot.",
 cost="Omniscient Growth is $69 a month for all five, or $169 if everyone uses the AI agent. Day AI starts at $60 a month for one Professional agent with four free teammates, or $300 if all five have their own. Its prices are for a year paid upfront.",move=False)},
lightfield=dict(name="Lightfield",domain="lightfield.com",screen="ask",
 title="Lightfield Alternative With Public Pricing",desc="Compare Omniscient and Lightfield on leads, outreach, AI, setup and billing. See every feature side by side and find the AI CRM that fits your team.",
 h1="An AI CRM you can start using today",lead="Sign up free, connect your inbox and find your first buyers this afternoon. See how Omniscient compares with Lightfield, feature by feature.",
 glance=[("Price","$19 or $69 a month","A quote from sales"),("Getting started","Sign up on your own","Starts with a demo"),("Billing","Monthly","Yearly"),("One more seller","$20 a month with the AI","$200 a month for a capture seat")],
 gains=[("search","Find buyers from one sentence","Describe who you sell to and get people with work emails, each with a fit score."),("deals","Updates with the customer's words","Otto suggests the new stage, amount or next step and shows the sentence behind it."),("follow","Outreach that runs every day","Send follow-ups by email, and add LinkedIn steps on Growth.")],
 good="Yes, if you want to see the price, start on your own and pay monthly. Lightfield is the better fit if you want its team to move your old CRM, or if you need call recording and a score for every target account.",
 cost="Omniscient Growth is $69 a month for all five, or $169 if everyone uses the AI agent. Lightfield gives its plan prices on a sales call and bills yearly.",move=False),
monaco=dict(name="Monaco",domain="monaco.com",screen="people",
 title="Monaco Alternative From $19 a Month",desc="Compare Omniscient and Monaco on leads, outreach, AI, hands-on help and price. See every feature side by side and find the AI CRM that fits your team.",
 h1="Run your own outreach from $19 a month",lead="Find buyers, write to them and track every deal, at a price you know in advance. See how Omniscient compares with Monaco, feature by feature.",
 glance=[("Price to begin","Free, then $19 a month","$10,000 upfront"),("Your monthly bill","The same each month","Depends on what you use"),("Getting started","Sign up on your own","Starts with a demo"),("Users","Unlimited on paid plans","Unlimited")],
 gains=[("search","Choose exactly who you contact","Describe the buyer you want and pick from people with work emails."),("signals","Reach out at the right time","See when someone you know changes jobs. Growth adds companies that are hiring and the ones visiting your website."),("deals","See why a deal changed","Each suggested update comes with the customer's own words, so you can check it in seconds.")],
 good="Yes, if your team wants to run its own outreach at a fixed monthly price. Monaco is the better fit if you have the budget for an experienced seller to build and run it with you.",
 cost="Omniscient Growth is $69 a month for all five, or $169 if everyone uses the AI agent. Monaco starts with $10,000 upfront, which it says lasts most customers about three months, and then charges for what you use. Users are unlimited.",move=False),
)
