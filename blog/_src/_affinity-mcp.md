---
title: "Affinity MCP: Features, Setup and 3 Alternatives"
slug: affinity-mcp
target_keyword: "affinity mcp"
meta_description: "Affinity MCP connects your deal data to Claude, ChatGPT, Gemini and Copilot. See which plans have it, how to set it up, what to ask first, and 3 alternatives."
type: how-to
topic: crm
updated: 2026-12-27
summary: "What Affinity's MCP server can look up and write, how a fund sets it up, and the questions that make a Monday partner meeting shorter."
---

# Affinity MCP: Features, Setup and 3 Alternatives

Every fund has the same Monday meeting. Someone reads the deal list aloud. Someone asks "didn't we meet them last year?" Three people look at the ceiling. Then a partner says "I think Priya knew their old CFO", Priya is on a plane, and the item moves to next Monday.

The answer was in Affinity the whole time. It records who met whom and how well they know each other, which is the reason funds buy it. It's only that nobody searches a CRM while eight people are waiting.

Affinity MCP lets you put that question to Claude, ChatGPT, Gemini or Copilot in one sentence, and get it answered before the coffee arrives.

**Affinity MCP is a server run by Affinity that connects your firm's deals, notes, meetings and relationship scores to AI apps. It's included from the Scale plan up. Add `https://mcp.affinity.co/mcp` to your AI app, or find Affinity in Claude's directory, and sign in. The AI sees what your own Affinity permissions allow.**

## What It Can Do

Affinity lists 31 tools for Claude. Sorted by what you'd use them for, the ones on show look like this:

```graphic
kind: rows
# What the AI can do in Affinity
Who knows whom | [+ Read] | How strong the tie is between your team and a person
Look someone up | [+ Read] | Company and person details, and which lists they're on
Read the history | [+ Read] | Notes, meetings and pieces of meeting transcripts
Work with lists | [~ Read and add] | See a list, its fields and entries, and add an entry
Write | [~ Add] | Create a note or a reminder
```

The first row is the one you can't get elsewhere. Any CRM server can tell you a company's stage. Affinity's can tell you that Priya has the strongest tie to their old CFO, because it has been scoring your firm's emails and meetings all along.

The rows about writing are modest, and I think that's right for a fund. Affinity's own page says more write actions are coming. For now, think of it as a very good analyst who's allowed to leave notes.

On plans with MCP you also get 12 ready-made skills from Affinity Ascend, its set of AI agents. Those are recipes for common jobs, so you don't start from an empty box.

## Before You Start: Check Your Plan

This catches people. Affinity has four plans, and **the smallest one, Essential, doesn't include the MCP server**. Scale, Advanced and Enterprise do. [Affinity's pricing page](https://www.affinity.co/pricing) lists what else comes with each.

There's also an allowance. On Scale and Advanced, MCP questions count toward the monthly number of API calls your firm gets. On Enterprise there's no ceiling. People asking questions in a chat are unlikely to notice it. A data team that syncs everything to a warehouse each night, plus an eager AI, might. If that's you, ask Affinity how much you're using today.

## How to Set Up Affinity MCP

### In Claude, for one person

```steps
1. Open the directory: Click the + under the message box, then Connectors, then Manage connectors.
2. Find Affinity: Search for it and check that it says "Made by Affinity".
3. Connect: Click Connect and follow the sign-in.
4. Switch it on: In a chat, click +, then Connectors, and turn Affinity on.
```

### In Claude, for the whole firm

On a Team or Enterprise plan, an owner goes first: Organization settings, Connectors, Browse connectors, pick Affinity, **Add to your team**. Then each person signs in with their own Affinity account.

Don't skip the "own account" part to save time. Funds have deals that half the firm shouldn't see, and with separate logins the AI follows the same walls you've already built.

While you're there, the owner can open the connector's Tools tab and set each action to Always allow, Always ask or Blocked. I'd allow the reading ones and put creating notes and list entries on Always ask.

### In ChatGPT, Gemini and Copilot

Affinity supports all three. You paste its server address into the app:

`https://mcp.affinity.co/mcp`

Where you paste it depends on the app, and those menus change every few months. Affinity's help center has the current clicks for each, linked from [its announcement](https://www.affinity.co/blog/affinity-is-building-the-best-mcp-for-private-capital).

### The first question

Ask something a partner can check from memory:

> Using Affinity, who at our firm has the strongest relationship with [person], and when did we last meet them?

## A Monday Meeting With It On

Say you're a seven-person fund that backs food companies. Forty names on the active list, three partners, one associate who prepares the meeting every Sunday night and would like her Sundays back.

Here's what she could run instead, in this order:

![Four questions to ask Affinity MCP around a Monday partner meeting: before, during, after and mid-week](/assets/blog/affinity-mcp/monday.svg)

**Sunday, five minutes, before the meeting:**

> Go through our "Active deals" list in Affinity. For each company in Diligence or Partner Meeting, give me: what changed since last Monday, the last meeting and who was in it, and one open question from our notes. One line each. Say "nothing new" if there's nothing new.

"Nothing new" is the useful answer. Out of forty companies, perhaps nine have moved. You can talk about nine companies.

**In the room, when someone says "didn't we meet them?":**

> Have we ever met anyone from [company]? List the dates, who was there, and what we wrote down. Quote the note about why we passed, if we did.

A pass from two years ago, in the partner's own words, settles more arguments than any model.

**After the meeting:**

> Create a note on [company]: [what was decided]. Add a reminder for me to call the founder on Thursday. Show me both before you save.

**On a slow Wednesday:**

> Which founders did we meet in the last year, liked, and haven't spoken to for four months? Use the notes to judge "liked". Tell me who on our team knows each one best.

That last one is my pick. Funds don't lose deals because nobody knew the company. They lose them because everyone meant to stay in touch.

## Where It Falls Short

**It answers from what was captured.** If a partner keeps their notes in a paper notebook, and there's always one, those meetings exist only as calendar entries.

**Relationship scores aren't opinions.** Forty emails with a lawyer can look like a warm friendship. Before you ask someone for an introduction based on a score, ask them.

**Mind the other tools in the chat.** If the same chat has Affinity, your inbox and web search all switched on, a confidential deal name can end up in a search query. Turn off what you don't need for that conversation.

**Ask your compliance person.** Some deal information comes with a signed agreement about who may process it. Better to have that chat before a demo to the whole firm.

## 3 Affinity MCP Alternatives

If you run a private fund and Affinity fits, stay. We don't know of a CRM server with relationship strength built in the same way. These are for people who want something Affinity isn't made for, or who are on Essential and wondering whether to move up or move on.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | A CRM that fills itself in | Every plan | A company that sells to customers
Affinity | affinity.co | A CRM for private capital | Scale and up | A fund that lives on who knows whom
folk | folk.app | A light CRM built around people | Every plan | A small fund or studio
Attio | attio.com | A CRM you shape yourself | Every plan | A fund that wants its own data model
```

**folk** thinks in people rather than deals, which suits small investors, studios and agencies. Its MCP server is on every plan, at `https://mcp.folk.app/mcp`. It's lighter: you get contacts, notes and history, and less of the fund machinery.

**Attio** is for the person at the fund who enjoys building things. You can model funds, companies and people as you like, and its server can search notes by meaning, read call transcripts and even add fields. It's included on all plans. Expect to spend a week deciding how your data should look.

**[Omniscient](/)** is ours, and I'll be plain: it isn't made for investing. There's no relationship score and no fund setup. Look at it if you're here because you sell something, or if you're a portfolio company whose investor swears by Affinity. It finds leads from a description, keeps every email and meeting on the right account, and on Pro it writes up your calls and suggests the next step. It [connects to Claude, ChatGPT and Cursor](/product/mcp/) on every plan, with read only as an option.

![Call notes in Omniscient with a summary, what was learned and the next steps for each side](/assets/blog/product/call-notes.webp "What a sales team gets after a call: who signs, what they compared, and who owes what")

If you also use Omniscient, its Chrome extension shows a company's record next to its website, so you can check a fact without a prompt.

![A company's record in the Omniscient side panel, next to the company's own page](/assets/blog/product/extension-company.webp "See your history with a company while you read about it")

Here are Omniscient's main features:

- **Lead lists:** describe your buyer in a sentence and get people with verified work emails, on every plan
- **Chrome extension:** save people from LinkedIn, Gmail, and company websites, and see their record beside the page, on every plan
- **Email outreach:** unlimited emails from your own mailboxes, with follow-ups that stop when someone replies, on every plan
- **Email and calendar sync:** works with Gmail and Outlook, and goes back up to a year, on every plan
- **Pipeline board:** drag deals from the first call to won, on every plan
- **MCP, API, and about 100 apps:** use your CRM from Claude, ChatGPT, or Cursor, and connect tools like Slack, on every plan
- **Call notes and meeting briefs:** from Zoom, Google Meet, and Teams, with no bot in the call, on Pro
- **Ask Otto and deal updates:** answers about any customer, and suggested changes to your deals, on Pro
- **Sales forecast and deal reviews:** see what's likely to close and what each deal needs next, on Pro

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=affinity-mcp&start=crm
```

## Conclusion

Affinity MCP is worth switching on if you're on Scale or above, because it puts the most valuable thing Affinity knows, who knows whom, one sentence away. Connect it for one associate this week, run the Sunday prompt, and bring the result to the meeting without saying where it came from.

When somebody asks how you knew all that, you'll have your rollout.

```faq
Q: Does Affinity have an MCP server?
A: Yes. Affinity runs it, so there's nothing to install. It works with Claude, ChatGPT, Gemini and Copilot.
Q: Which Affinity plans include MCP?
A: Scale, Advanced and Enterprise. Essential doesn't include the hosted MCP server.
Q: What is the Affinity MCP server URL?
A: It's https://mcp.affinity.co/mcp. In Claude you can also find Affinity in the directory and connect from there.
Q: Can Affinity MCP update deals?
A: It can create notes, reminders and list entries, and Affinity describes updating records as deals progress. Affinity says it's adding more write actions over time, so check the tool list in your AI app for what's on today.
Q: Is confidential deal data safe with it?
A: The AI gets the same access as the person who signed in. The rest is up to your firm: use a business plan of your AI app, keep separate logins, and check any confidentiality agreements that limit who may process the information.
```

```cta
Selling rather than investing? See what Omniscient does with your own inbox and calendar.
```
