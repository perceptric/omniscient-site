---
title: "Outreach MCP: Features, Setup and Similar Tools (2027)"
slug: outreach-mcp
target_keyword: "outreach mcp"
meta_description: "Outreach MCP lets Claude, ChatGPT and Copilot read calls, build sequences and add prospects. How to switch it on, what to set first, and similar tools."
type: how-to
topic: crm
updated: 2026-12-30
summary: "What Outreach's MCP server can do in a chat, the admin setting to turn on first, and five prompts for a sales manager who takes over 40 sequences."
---

# Outreach MCP: Features, Setup and Similar Tools (2027)

Outreach holds a lot of information that's slow to review by hand, such as recorded calls, bounce rates and old sequences. Its MCP server lets you ask an AI app about all of it in plain words. It can also build sequences and enroll prospects, so it's worth setting the permissions before your team starts.

This guide explains what the server can do, how an admin turns it on, and which actions need extra care. You'll also find five prompts for reviewing a set of sequences, and a comparison with Apollo, Salesloft and Omniscient.

**Outreach MCP is a server from Outreach that lets AI apps such as Claude, ChatGPT, Copilot and Gemini read and act on your Outreach data: prospects, accounts, deals, sequences, templates and recorded calls. It needs the Amplify add-on, and an admin has to switch it on. Then each person signs in with their own Outreach account.**

MCP stands for Model Context Protocol, the shared standard that connects AI apps to other software.

## What Outreach MCP can do

Outreach lists more than 60 tools. The most useful way to look at them is by what each group can change:

```graphic
kind: rows
# Outreach's tools, grouped by what they can change
Calls | [+ Read] | Search calls and Kaia meetings by keyword or topic, and pull transcripts, summaries and scorecards
Accounts and deals | [~ Read and write] | Look up, ask questions about and create. Check your app for updates
Sequences | [~ Read and write] | Find, build, edit, switch on and off, see who's in which step
Prospects in sequences | [~ Read and write] | Add people in bulk, or remove them
Deleting | [- Off by default] | Sequences, prospects, accounts and deals, with a confirmation each time
```

**Call search** may be the most valuable group for a manager. You can ask for every call this quarter where a buyer mentioned a competitor's price, and get the quotes back. Doing that by hand means listening to hours of recordings.

**Sequence building** saves setup time. The AI can create a sequence, add steps and enroll people, all from one conversation.

**Updating records** is less clear. Outreach's help page lists tools that update accounts, prospects and deals, but an answer further down the same page says updates aren't supported yet. Check the tool list in your own AI app, since that shows what your account has today.

## How to set up Outreach MCP

### Turn it on as an admin

```steps
1. Check for Amplify: The MCP server comes with Outreach's Amplify add-on, with active credits. If you don't have it, your account executive at Outreach can tell you what it costs.
2. Open the setting: Sign in as an admin and go to Administration, then Organization, then Org Info.
3. Turn on MCP Server: Flip the switch in the MCP Server section.
4. Set create and delete: Two more switches sit next to it. Create is on by default and delete is off.
```

If the switch is gray, your organization probably doesn't have Amplify enabled.

For step 4, consider turning create off for the first two weeks. Your team can get used to asking questions first. Outreach's help page doesn't say whether that switch also covers adding prospects or turning sequences on, so set those to ask every time in your AI app as well.

### Connect Claude

Go to Customize, then Connectors, then Add, then Browse Connectors, and search for Outreach. Click Connect and sign in.

The sign-in uses whichever Outreach account your browser is already logged into. If you have a sandbox as well as a live account, check which one is open before you click.

### Connect ChatGPT

ChatGPT needs Developer Mode, which you'll find under the gear icon at chatgpt.com/apps, in Advanced Settings. Then choose **Create app**, give it a name, and paste this as the server URL:

`https://api.outreach.io/mcp/`

To check the connection, ask this question. It should answer with your name:

> Who am I in Outreach?

Copilot, Gemini, Agentforce and VS Code work too, and Outreach's [overview page](https://support.outreach.io/support/solutions/articles/159000425158) links to the steps for each.

## Five prompts for taking over 40 sequences

Say you've just taken over a team of nine reps who sell tracking for forklift fleets. There are 40 sequences, and you don't know yet which ones work. These prompts take you from a first overview to one improved sequence in about a week.

![Five prompts in order: list the sequences, find who is stuck, hear the objections, draft one sequence, then enroll ten people](/assets/blog/outreach-mcp/week.svg)

**Monday: see what's there.**

> List all our Outreach sequences with the owner, whether they're on, and how many people are active in each. Mark the ones owned by someone who isn't on the team any more. Don't change anything.

**Tuesday: find the problems.**

> For each sequence that's switched on, count how many prospects are active, bounced, replied, paused and finished. Which three have the most bounces compared with their size?

A high bounce count usually points to a poor contact list. Fix the list before you rewrite any emails, because bounces can also hurt delivery for the rest of your team's email.

**Wednesday: learn what buyers say.**

> Search our recorded calls from the last 60 days where the buyer raised a concern about price, installation or the drivers. Give me the exact quote, the company and the date. Group them.

Real quotes are useful in a team meeting, because they show what buyers worry about in their own words. Check a few against the recordings before you share them.

**Friday: outline one sequence.**

> Using those quotes, outline a sequence of four emails and two calls for warehouse managers with 20 or more forklifts. The second email should answer the worry about drivers. Show me the outline only. Don't create it in Outreach.

**The next Monday: begin with ten people.**

> Create the sequence with the steps we agreed and leave it switched off. Then show me ten prospects you'd add, and wait.

Read all ten entries and check that each person fits. Then turn the sequence on yourself in Outreach, so the final decision to send is made by a person.

## Two actions that need care

**Switching a sequence back on.** When a sequence is enabled, the steps resume for everyone still enrolled. An old sequence called "test" might still have 340 people in it, and turning it on would start emailing all of them. Ask how many people are active before you enable anything.

**Adding people in bulk.** This runs as a batch, so mistakes are hard to stop halfway. New sequences made this way have a limit of 50 added people a day unless somebody changes it. Keep that limit in place while you're learning.

In Claude, open Customize, Connectors, Outreach, Tool permissions, and set both actions to ask every time. Outreach recommends "Always allow" for the smoothest experience. That's fine for tools that only read, but a confirmation is worth the extra click for anything that can email a prospect.

## Limits to know about

- **Drafts need your input.** Without details about your buyers, the AI tends to write generic emails. Quotes from your own calls make them more specific.
- **It isn't a data sync.** Outreach says the server is for fetching what you need in the moment, and it isn't meant for moving large sets of data.
- **It needs a licensed user.** Even an automatic agent has to run under an active Outreach user.
- **API limits apply.** One question can turn into several calls behind the scenes. Outreach says it can't predict how many, and they count toward your limits.

## Similar tools to Outreach MCP

If your Outreach renewal is coming up, it's worth comparing what other tools let you do from a chat:

```graphic
kind: table
# Four ways to do outreach from a chat
Tool | What its MCP can do | Best for
Outreach | Calls, deals and building sequences | A big team already on it, with Amplify
{apollo.io} Apollo | Finds people, gets emails, fills sequences | Teams that need the list as well
Salesloft | Looks up deals, people and call transcripts | A Salesloft team that wants answers only
{tryomniscient.com} Omniscient | Reads and updates people, companies and deals, drafts and sends single emails | A smaller team that wants one tool
```

### Apollo

- **Best for:** teams that need contacts as well as sequences
- **Pricing:** free plan available, then about $49 a seat a month billed annually on Basic. Check [Apollo's pricing page](https://www.apollo.io/pricing) for the current price

Apollo is a sales platform that combines a contact database with email sequences. Through MCP, the AI can find warehouse managers, get their email addresses and add them to an Apollo sequence in the same conversation. That suits a team whose main problem is finding people to contact.

**The drawback** is that looking up contacts uses your credits, and unused credits expire at the end of each billing cycle. Ask the AI how many credits a request will use before it runs.

### Salesloft

- **Best for:** teams already on Salesloft that want answers from their data
- **Pricing:** by quote, priced per user

Salesloft is a sales engagement platform for running outreach, analyzing calls and managing deals. Its MCP server is in Claude's directory. The tools listed there look up accounts, people, deals, conversations and call transcripts, so it works well for preparing meetings and reviewing deals.

**The drawback** is that none of the listed tools can build or fill a cadence, so you'd still do that in Salesloft. For teams that don't want AI starting any outreach, that limit can be a benefit.

### Omniscient

- **Best for:** B2B teams of up to about ten people that want leads, outreach and the CRM together
- **Pricing:** [$19 a month on Starter](/pricing/), or $69 on Growth with LinkedIn steps, for the whole team. Starter sends from 1 inbox and Growth from 3. Otto costs $20 a month for each person who uses it

[Omniscient](/) is an agentic CRM for B2B sales teams. It combines three things that Outreach customers usually buy from separate vendors: a contact database, [email and LinkedIn outreach](/product/outreach/), and the CRM where the replies and deals are kept. Its AI agent, Otto, finds people, writes emails and sorts the answers.

#### Finding the people for a sequence

Every plan includes one lead list that follows your ideal customer. For the forklift example, you'd enter warehouse managers, distribution companies, 200 to 2,000 employees, Ohio and Indiana. New people who fit keep arriving until the month's contacts are used.

The AI add-on is for teams that run several sequences with different buyers. You type each search to Otto, such as "Warehouse managers at distribution companies in Ohio and Indiana with 200 to 2,000 employees". It searches 808 million professionals, then shows 8 people to check before it builds the full list of 25 to 500. It skips your current customers and the companies your reps already have a deal with, so the sequence reaches new accounts only. Each person comes with a verified work email, which helps with the bounce problem from Tuesday's prompt.

![Otto answering a search for heads of operations at Midwest logistics companies with 48 leads, six listed by name, title and company](/assets/blog/product/otto-find-leads.webp "A list for a new sequence, found by describing the buyer")

#### Building the sequence

In Omniscient, a sequence is called a workflow. You place the steps on a canvas: an email, a wait of 3 days, a check for a reply, a second email, then a LinkedIn connection request. An email can have up to 3 versions, and their reply rates are compared after 50 sends each. That gives you a fair test of the email that answers the worry about drivers.

![A live workflow in Omniscient with a 3-day wait and a reply check, and the text of the email step open beside it](/assets/blog/product/workflow-email-step.webp "One email step open for editing, with fields such as the first name filled in for each person")

The workflow stops for a person when they reply, unsubscribe or book a meeting. Each reply gets a label, such as Interested or Out of office, so a rep can open the promising ones first. The Runs tab answers the Monday and Tuesday questions: who's in the workflow, which step they're on, and how many emails were sent and answered.

![The Runs tab of a workflow in Omniscient, with 9 emails sent, 3 replies, and four people with their current step and next date](/assets/blog/product/workflow-runs.webp "Sent and replied counts, above the people who are still in the workflow")

#### What you can do from Claude or ChatGPT

You paste `https://app.tryomniscient.com/api/mcp` into the AI app, sign in and press Allow. Then you can ask for "every open deal at a warehouse company with no reply in 30 days", add notes, or update up to 100 records in one request. It can also draft an email and send it, up to 20 an hour. The [MCP server](/product/mcp/) doesn't build sequences or enroll people in them, so you'd do that in Omniscient itself.

Here are Omniscient's main features for an outreach team:

- **Email outreach (Starter):** unlimited emails, sent Monday to Friday from 9 to 5 in each person's time zone by default
- **Sending limits (Starter):** 100 emails a day for a work mailbox, and a pause when 3% bounce
- **LinkedIn steps (Growth):** up to 15 requests and 40 messages a day from 1 account, with text your team writes
- **Lead list (every plan):** buyers who fit your ideal customer, with verified work emails. It brings up to 100 a month on Starter and 1,000 on Growth
- **Chrome extension (free):** saves up to 10 people per click from a LinkedIn search and adds them to a workflow
- **Otto's searches (AI add-on):** as many different lists as you need, and 2 more agents that look for other kinds of buyers
- **Call notes (AI add-on):** written from Zoom, Google Meet and Teams transcripts
- **MCP server (Starter):** 80+ tools for Claude, ChatGPT and Cursor

**The drawback** is scale. Growth connects 3 inboxes for the whole team, so nine reps couldn't each send from their own. There's also no phone dialer, no call recording and no coaching tools, and a sequence can't be started from a chat. For a 60-person sales team that depends on calls, Outreach is the better choice. A team of three that sells by email and LinkedIn would pay $129 a month on Growth with Otto for everyone.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=outreach-mcp&start=crm
```

## Conclusion

Outreach MCP is most useful at first as a way to review your data: calls, bounces and sequences. If you already have Amplify, there's little reason not to try it. If you don't, get the price of the add-on before you plan around it.

Ask an admin to turn it on with create switched off, then run the first three prompts. You'll come away with a clear list of what to fix, and you can add sequence building when your team is ready. We hope it makes those 40 sequences easier to sort out.

```faq
Q: Does Outreach have an MCP server?
A: Yes. Outreach runs it, and it works with Claude, ChatGPT, Microsoft Copilot, Gemini, Agentforce and other apps that support MCP.
Q: What is the Outreach MCP server URL?
A: It's https://api.outreach.io/mcp/. In Claude you don't need it, because Outreach is in the directory.
Q: Is Outreach MCP free?
A: It's part of the Amplify add-on, so it isn't on every plan. Outreach's account team gives the price. Your AI app may need its own paid plan too.
Q: Why is the MCP toggle grayed out in Outreach?
A: Most likely, your organization doesn't have Amplify enabled. Ask your Outreach account executive to add it.
Q: Can Claude send emails through Outreach?
A: It can create sequences, switch them on and add prospects, and the sequence then sends the emails. Treat those actions as sending, and approve each one.
```

```cta
Want leads, outreach and the CRM in one place? Try Omniscient with your own mailbox.
```
