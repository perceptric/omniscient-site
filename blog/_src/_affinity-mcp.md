---
title: "Affinity MCP: Features, Setup and 3 Alternatives"
slug: affinity-mcp
target_keyword: "affinity mcp"
meta_description: "Affinity MCP connects your deal data to Claude, ChatGPT, Gemini and Copilot. See which plans have it, how to set it up, what to ask first, and 3 alternatives."
type: how-to
topic: crm
updated: 2026-12-30
summary: "What Affinity's MCP server can look up and write, how a fund sets it up, and four prompts for preparing a weekly partner meeting."
---

# Affinity MCP: Features, Setup and 3 Alternatives

If your fund runs on Affinity, much of what you need for a partner meeting is already recorded there: who met a company, what they thought and who knows the founder best. Affinity MCP lets you ask for it in plain words from the AI app you already use.

This guide covers what the server can read and write, which plans include it, how to connect it safely, and four prompts to use around a weekly meeting. At the end, you'll find three alternatives in case Affinity isn't the right CRM for you.

**Affinity MCP is a server run by Affinity that connects your firm's deals, notes, meetings and relationship scores to AI apps. It's included from the Scale plan up. Add `https://mcp.affinity.co/mcp` to your AI app, or find Affinity in Claude's directory, and sign in. The AI sees what your own Affinity permissions allow.**

MCP stands for Model Context Protocol, a shared standard that lets AI apps use other software.

## What Affinity MCP can do

Affinity's listing in Claude's directory shows 31 tools. Grouped by what you'd use them for, the main ones are:

```graphic
kind: rows
# What the AI can do in Affinity
Who knows whom | [+ Read] | How strong the tie is between your team and a person
Look someone up | [+ Read] | Company and person details, and which lists they're on
Read the history | [+ Read] | Notes, meetings and pieces of meeting transcripts
Work with lists | [~ Read and add] | See a list, its fields and entries, and add an entry
Write | [~ Add] | Create a note or a reminder
```

**Relationship strength** is the most distinctive one. Affinity scores how well people at your firm know a contact, based on the emails and meetings it captures. Through MCP, you can ask who has the strongest tie to a founder and plan the introduction from there.

**Meeting history** is the other big time saver. The AI can read your notes, past meetings and parts of transcripts, then sum up what your firm already knows about a company.

**Writing is more limited.** The tools shown can create notes, reminders and list entries. Affinity says more write actions are coming, so check the tool list in your AI app before you plan a process around them.

Plans with MCP also include 12 ready-made skills from Affinity Ascend, its set of AI agents. They're instructions for common jobs, which gives your team a starting point.

## Before you start: check your plan

Affinity has four plans, and **the smallest one, Essential, doesn't include the MCP server**.

| Plan | Price, billed annually | MCP server | API calls a month |
|---|---|---|---|
| Essential | $2,000 per user a year | No | Not stated |
| Scale | $2,300 per user a year | Yes | 100,000 |
| Advanced | $2,700 per user a year | Yes | 100,000 |
| Enterprise | Custom | Yes | Unlimited |

For a team of seven, moving from Essential to Scale adds $2,100 a year. Every plan also has a contract minimum, so ask for that figure too. [Affinity's pricing page](https://www.affinity.co/pricing) lists what else each plan adds.

On Scale and Advanced, questions asked through MCP count toward the monthly API calls. A team asking questions in a chat is unlikely to use them up. If you also sync Affinity to a data warehouse every night, ask Affinity how much you're using before you roll MCP out.

## How to set up Affinity MCP

### In Claude, for one person

```steps
1. Open the directory: Click the + under the message box, then Connectors, then Manage connectors.
2. Find Affinity: Search for it and check that it says "Made by Affinity".
3. Connect: Click Connect and follow the sign-in.
4. Switch it on: In a chat, click +, then Connectors, and turn Affinity on.
```

### In Claude, for the whole firm

On a Team or Enterprise plan, an owner goes first: Organization settings, Connectors, Browse connectors, pick Affinity, **Add to your team**. Then each person signs in with their own Affinity account.

Separate accounts matter here. Many funds have deals that only some people may see, and the AI follows the permissions of whoever signed in. A shared login would remove that protection.

The owner can also open the connector's Tools tab and set each action to Always allow, Always ask or Blocked. A sensible start is to allow the reading tools and set the ones that create notes and list entries to Always ask.

### In ChatGPT, Gemini and Copilot

Affinity supports all three. You paste its server address into the app:

`https://mcp.affinity.co/mcp`

Where you paste it depends on the app, and those menus change often. [Affinity's announcement](https://www.affinity.co/blog/affinity-is-building-the-best-mcp-for-private-capital) links to the current steps for each one.

### The first question

Start with something a partner can confirm from memory, so you know the connection works:

> Using Affinity, who at our firm has the strongest relationship with [person], and when did we last meet them?

## How to use it around a weekly partner meeting

Say you're a seven-person fund that backs food companies. You have forty names on the active list, and an associate spends every Sunday preparing the Monday partner meeting. These four prompts can shorten that work:

![Four questions to ask Affinity MCP around a Monday partner meeting: before, during, after and mid-week](/assets/blog/affinity-mcp/monday.svg)

**Before the meeting:**

> Go through our "Active deals" list in Affinity. For each company in Diligence or Partner Meeting, give me: what changed since last Monday, the last meeting and who was in it, and one open question from our notes. One line each. Say "nothing new" if there's nothing new.

Allowing "nothing new" keeps the summary short and discourages the AI from padding it. If nine of the forty companies have changed, you can spend the meeting on those nine.

**During the meeting, when someone asks if you've met a company:**

> Have we ever met anyone from [company]? List the dates, who was there, and what we wrote down. Quote the note about why we passed, if we did.

Asking for the quote matters, because the original reason for passing is more useful than a summary of it. You can see right away whether that reason still applies.

**After the meeting:**

> Create a note on [company]: [what was decided]. Add a reminder for me to call the founder on Thursday. Show me both before you save.

**Later in the week:**

> Which founders did we meet in the last year, liked, and haven't spoken to for four months? Use the notes to judge "liked". Tell me who on our team knows each one best.

This one helps you stay in touch with promising founders before they raise again. Read the list yourself before you act on it, since "liked" is the AI's reading of your notes.

## Limits to plan for

- **It can only use what was captured.** If a partner keeps notes on paper, those meetings show up as calendar entries with no detail.
- **Relationship scores are estimates.** Forty emails with a lawyer can look like a close relationship. Ask your colleague before you request an introduction based on a score.
- **Other tools in the chat can expose names.** If Affinity and web search are both on, a confidential deal name could end up in a search query. Turn off what you don't need for that conversation.
- **Some deal information is restricted.** Confidentiality agreements may limit who can process it, so talk to your compliance lead before you open this to the whole firm.

## 3 Affinity MCP alternatives

Affinity is a strong choice for private capital firms, and its relationship scoring is hard to replace. The options below suit you if you want something lighter, more flexible or made for selling, or if you're on Essential and deciding whether to upgrade.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | An agentic CRM for the whole sales motion | Both plans | A company that sells to customers
Affinity | affinity.co | A CRM for private capital | Scale and up | A fund that relies on introductions
folk | folk.app | A light CRM built around people | Every plan | A small fund or studio
Attio | attio.com | A CRM you shape yourself | Every plan | A fund that wants its own data model
```

### folk

- **Best for:** small investors, studios and agencies that manage relationships
- **Pricing:** from $24 per user a month, billed yearly

folk is a CRM organized around contacts. It syncs email, calendar and WhatsApp on every plan, and its Chrome extension saves people from LinkedIn, Gmail and other websites. The MCP server, at `https://mcp.folk.app/mcp`, lets you search and update folk from Claude or ChatGPT.

**The drawback** is that deals and custom objects start on Premium, at $48 per user a month billed yearly. It also isn't designed for funds the way Affinity is, so choose it when you mainly need shared contacts and history.

### Attio

- **Best for:** funds that want to design their own data model
- **Pricing:** free for up to 3 people, then from $40 a month for the workspace and first user, billed yearly

Attio is a customizable CRM that pulls in contacts from your email and calendar. You decide how funds, companies and people relate to each other. Its MCP server is on every plan, and it can search notes by meaning, read call transcripts and create new fields.

**The drawback** is setup time, since you design the structure yourself. Custom objects start on Pro, at $100 a month for the workspace and first user, then $79 for each extra user, billed yearly. Pick Attio if someone on your team enjoys that kind of work and will own it.

### Omniscient

- **Best for:** B2B companies that want one CRM for finding leads, outreach and deals
- **Pricing:** [From $19 a month](/pricing/) for your whole team, with 1 inbox connected. Growth is $69 with 3 inboxes and LinkedIn, and the AI agent is $20 for each person who uses it

[Omniscient](/) is an agentic CRM for sales teams. It finds leads from a description, sends outreach from your own mailbox, and keeps each email and meeting on the right account. Its [MCP server](/product/mcp/) connects to Claude, ChatGPT and Cursor at no extra cost, and you can choose read-only access.

![Call notes in Omniscient with a summary, what was learned and the next steps for each side](/assets/blog/product/call-notes.webp "Call notes with a summary, what the buyer said and the next steps for each side")

There's also a Chrome extension that shows a company's record next to its website, so you can check your history with a company while you read about it.

![A company's record in the Omniscient side panel, next to the company's own page](/assets/blog/product/extension-company.webp "A company's record beside its own website")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails
- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year
- **Pipeline board:** drag deals from the first call to won
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next

**The drawback** for investors is that Omniscient isn't made for investing. It has no relationship score and no fund setup, so a fund is better served by Affinity, folk or Attio. Starter comes to $228 a year for a whole team, well below $288 a person on folk Standard or $2,300 a person on Affinity Scale, but a fund would be paying for sales tools it may never open. It fits portfolio companies and other teams that sell to customers.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=affinity-mcp&start=crm
```

## Conclusion

If your firm is on Affinity's Scale plan or above, the MCP server is already included and worth trying. It makes your meeting history and relationships much quicker to search. On Essential, compare the cost of upgrading with the hours your team spends preparing for meetings.

To begin, connect one person, run the prompt for the weekly meeting and check the answers against Affinity itself. Once you trust the results, add the rest of the firm with their own logins. We hope it makes your next partner meeting easier to prepare.

```faq
Q: Does Affinity have an MCP server?
A: Yes. Affinity runs it, so there's nothing to install. It works with Claude, ChatGPT, Gemini and Copilot.
Q: Which Affinity plans include MCP?
A: Scale, Advanced and Enterprise. Essential doesn't include the hosted MCP server.
Q: What is the Affinity MCP server URL?
A: It's https://mcp.affinity.co/mcp. In Claude you can also find Affinity in the directory and connect from there.
Q: Can Affinity MCP update deals?
A: It can create notes, reminders and list entries, and Affinity describes updating records as deals progress. Affinity says it's adding more write actions over time, so check the tool list in your AI app for what's available today.
Q: Is confidential deal data safe with it?
A: The AI gets the same access as the person who signed in. The rest is up to your firm: use a business plan of your AI app, keep separate logins, and check any confidentiality agreements that limit who may process the information.
```

```cta
Does your company sell to other businesses? See what Omniscient does with your own inbox and calendar.
```
