---
title: "How to Use ChatGPT With Your CRM? (2027)"
slug: chatgpt-crm
target_keyword: "chatgpt crm"
meta_description: "Connect ChatGPT to HubSpot, Attio, Pipedrive, Close, folk or Omniscient. Follow the setup steps for each CRM, then copy 10 prompts for deals, calls and data."
type: how-to
topic: crm
summary: "How to connect ChatGPT to six popular CRMs, 10 prompts to copy, and the settings to check so your customer data stays safe."
published: 2026-12-28
updated: 2026-12-28
---

# How to Use ChatGPT With Your CRM? (2027)

You can connect ChatGPT to your CRM and just ask it things. "Which of my deals close this month?" "What did we promise this customer?" It reads your real records and answers.

Not that long ago, you had to export your deals, paste them into the chat, and hope nothing changed by the afternoon. Now it's live. You can ask the same question on Monday and Thursday and get the right answer both times.

And it's easier to set up than you'd think. You find your CRM in ChatGPT's plugin directory, sign in, pick what ChatGPT can do, and that's about it.

In this post, I'll show you how to connect ChatGPT to HubSpot, Attio, Pipedrive, Close, folk, and Omniscient (that last one is ours). Then I'll give you 10 prompts to copy, and a few settings I'd check before you let your whole team in.

```callout
These steps come from each company's own help pages, read on December 27, 2026. ChatGPT moves its menus around a lot, so if a guide says "Plugins" you may see "Apps" instead.
```

## What can ChatGPT do with your CRM?

Quite a lot. It can look up records, sum up everything that's happened with a customer, write messages, and create or update records. It can only do what your CRM allows and what you have permission to do.

It works through something called MCP, which stands for Model Context Protocol. You don't really need to know how it works. The short version is that your CRM gives ChatGPT a set of tools, like "search deals" or "add a note", and ChatGPT picks the right one for what you asked.

![How ChatGPT works with your CRM in four steps: you ask in plain words; ChatGPT calls your CRM through its plugin or MCP server; the CRM checks your permissions and sends back live records; you approve any change before it saves](how-it-works.svg "One question, four steps")

Here's where I think it's the most useful:

- **Before a call:** It reads your notes, emails, and open deals, and writes you a one-page brief.
- **After a call:** You paste in your messy notes, and it saves a clean version to the right deal.
- **When you're looking at your pipeline:** It finds the deals with no next step, or the ones nobody has touched in two weeks.
- **On a slow afternoon:** It finds contacts with no job title, so you can fill them in.

Your CRM is still where everything lives. ChatGPT is just another way to get to it.

## Which CRMs work with ChatGPT?

All six CRMs in this post have an official connection, on every plan. The difference is in how you add it and what ChatGPT can change:

| CRM | How you connect | What ChatGPT can change | CRM plan you need |
|---|---|---|---|
| HubSpot | Plugin directory | Create and update records, no deleting | Any plan |
| Attio | Plugin directory | Create and update records | Any plan |
| Pipedrive | Plugin directory or server address | Create and update records | Any plan |
| Close | Plugin directory | You choose: read, write or delete | Any plan |
| folk | Server address | Create and update records | Any plan |
| Omniscient | Server address | You choose: read only, or read and write | Any plan |

Don't see yours? Search for it in ChatGPT's plugin directory. If it's not there, search for "MCP" in your CRM's help center. A lot of them have a server address even if they don't have a plugin.

## How to connect ChatGPT to your CRM

There are two ways to do this. A plugin takes about three clicks. A server address takes a bit longer, because you have to turn on a setting in ChatGPT first.

![Two ways to connect ChatGPT to a CRM. A plugin suits HubSpot, Attio and Close: search, connect and sign in. A server address suits folk and Omniscient: turn on developer mode, paste the address, then sign in](ways-to-connect.svg "Start with the plugin directory")

Here's how to do it for each one.

### HubSpot

HubSpot's connector works on every plan, including the free one. If you're not a Super Admin, one of them has to approve it first. So send that message now, before you do anything else.

```steps
1. Open the directory: In ChatGPT's left sidebar, click Plugins, then search for HubSpot.
2. Install it: Click Install plugin, then Continue to HubSpot.
3. Sign in: Log in and choose the HubSpot account you want to use.
4. Pick permissions: Select what ChatGPT may see and change, then click Connect App.
```

A few things to know:

- ChatGPT can create or update 10 records at a time
- It can't delete anything
- If you put the word "HubSpot" in your prompt, the connector turns on by itself

You can see everything it has access to in [HubSpot's guide](https://knowledge.hubspot.com/integrations/connect-your-hubspot-account-to-chatgpt).

### Attio

This one's really quick. Open Apps in ChatGPT, search for Attio, and click Connect. Then sign in, pick your workspace, and click Confirm. ChatGPT gets the same access you have, so it can't see anything you can't.

The best part of the [Attio plugin](https://attio.com/apps/chatgpt) is that it comes with ready-made skills:

- Meeting prep
- Pipeline reviews
- Follow-ups
- `/end-of-day`, which goes through the day's calls and emails and suggests updates for your pipeline

I'd make that last one a habit.

### Pipedrive

Pipedrive is in ChatGPT's directory too, and its [MCP page](https://www.pipedrive.com/en/features/mcp-server) says every plan is included. Just know that what you ask counts toward a token limit, and the limit depends on your plan.

You can also add it with an address. [Pipedrive's ChatGPT guide](https://support.pipedrive.com/en/article/mcp-chatgpt) says you need a Pro, Business, Enterprise, or Edu ChatGPT plan for this:

```steps
1. Turn on developer mode: In ChatGPT's settings, open Security and login, scroll down and enable Developer mode.
2. Create the plugin: Go to Plugins, click +, and name it Pipedrive MCP.
3. Paste the address: In the Connection field, enter https://mcp.pipedrive.ai/mcp and click Create.
4. Approve access: Review the permissions in the Pipedrive window and click Allow and install.
```

### Close

Search for Close in the plugin directory (it's called Close CRM for ChatGPT) and click Connect. After you sign in, [Close asks how much ChatGPT can do](https://help.close.com/integrations/chatgpt):

- **Read:** it can only look at your data
- **Write safe:** it can also create new things, like notes, tasks, and email drafts
- **Write destructive:** it can also edit and delete what's already there

Go with Write safe. ChatGPT can add a note after your call, but it can't overwrite something by mistake.

And if you've been using the old Close CRM GPT, switch over. The plugin replaces it.

### folk

folk doesn't use the directory, so you'll need to paste in an address. In ChatGPT, go to Settings, then Apps, then Advanced settings, and turn on Developer mode. Click Add Connector, enter `https://mcp.folk.app/mcp`, and sign in to folk.

It's included in [every folk plan](https://www.folk.app/pricing), so there's nothing extra to buy.

### Omniscient

Omniscient is our own agentic CRM. It works with ChatGPT on every plan, and you connect it with one address:

```steps
1. Turn on developer mode: It's the same ChatGPT setting as for Pipedrive and folk.
2. Paste the address: Add a new connector and enter https://app.tryomniscient.com/api/mcp.
3. Sign in: An owner or admin of your workspace signs in and approves the connection.
4. Choose access: Pick read only, or read and write. You can turn it off at any time.
```

After that, ChatGPT can search your CRM, open and list records, update a record, and add a note.

What I like here is what ChatGPT gets to read. Each record keeps what your customers said in their own words, so you're not getting an answer based on one little status field:

![The Lumen Health record in Omniscient with a brief at the top and three facts, each with the customer's own words and how long ago they said them](/assets/blog/product/company-record.webp "A company record in Omniscient")

There's a Chrome extension too. It shows the same record next to someone's LinkedIn profile or email, so you can check a customer without asking anything.

![A person's full record in the Omniscient side panel, next to their LinkedIn profile](/assets/blog/product/extension-record.webp "Everything you know about someone, next to their profile")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=chatgpt-crm&start=crm
```

## 10 ChatGPT prompts for your CRM

Copy these and swap out the words in brackets. I'd start with the first three, because they only read your data. You can't break anything.

**See if it works**

1. "Which [CRM] workspace am I connected to? Find [company] and tell me what we know about them."

**Look things up**

2. "In [CRM], show my open deals that close this month, sorted by amount. Mark the ones with no next step."
3. "Which of my open deals have had no email or meeting in the last 14 days? List the owner and the last thing that happened."

**Get ready and follow up**

4. "I'm meeting [company] at [time]. Read our notes, emails and open deals, then write a one-page brief. End with three questions I should ask."
5. "Here are my notes from today's call with [company]: [notes]. Add a clean summary to the deal. Show it to me before you save it."
6. "Draft a follow-up email to [person]. Use what we agreed on the last call, and keep it under 120 words."

**Find patterns**

7. "Read the notes on the last 10 deals we lost. What reasons come up more than once? Quote the notes."
8. "Which objections about price came up this month, and in which deals?"

**Clean things up**

9. "Find contacts at [company] with no job title. List them, but don't change anything."
10. "Show me open deals with a close date in the past. Suggest a new date for each and wait for my OK."

Number 7 is my favorite. Most of us never go back and read the notes on deals we lost, and that's where the good stuff is.

You'll also notice that 5, 9, and 10 tell ChatGPT to wait. Keep doing that. It's really easy to make a wrong change in a CRM and really hard to notice it later.

### How to write a better CRM prompt

Tell it which record, which field, and what to do. Here's the same request, written two ways:

```graphic
kind: cols
# The same request, written two ways
col: Vague | [- Guesses]
- "Add Brightline to the CRM"
- Could mean a company, a person or a deal
- May create a duplicate
col: Clear | [+ Works]
+ "Create a deal for Brightline Freight, brightline.io"
+ "Stage: Discovery. Owner: me"
+ "Show me the record before you save it"
```

Adding a website or an email helps too. [Attio's guide](https://attio.com/help/reference/how-to-guides/attio-mcp-prompts-and-best-practices), for example, says it lets Attio update the record you already have instead of making a second one.

## How to keep your CRM data safe in ChatGPT

Your CRM is full of names, emails, and private notes. So before you tell the whole team about this, take ten minutes and go through these:

```graphic
kind: rows
# Check these before your team connects
Access | [= Start with read only] | Add write access once you trust the answers
Approvals | [= Ask every time] | HubSpot suggests setting write tools to Needs Approval
Training | [= Turn it off] | On personal plans, look under Settings, Data controls
People | [= Own logins] | Each person signs in, so each sees only their own records
Exit | [= Know the off switch] | You can disconnect from ChatGPT or from the CRM
```

The one people forget is training. [HubSpot's FAQ](https://knowledge.hubspot.com/integrations/frequently-asked-questions-ai-connectors) says data from its connector isn't used for training on ChatGPT's Business, Enterprise, and Education plans. But on Free, Go, Plus, and Pro, you have to opt out yourself in the settings. If your team works with customer data every day, I'd just get a business plan.

Also, take a look at who can see what in your CRM. ChatGPT follows each person's permissions. So if your new hire can see every deal in the CRM, they can ask ChatGPT for a list of every deal.

## When ChatGPT isn't the right tool

ChatGPT waits for you to ask. It's not watching your inbox, and it won't write up a meeting you forgot about (unless you set that up yourself).

So for anything that should happen every single time, let your CRM do it:

| Job | Better place to do it |
|---|---|
| A one-off question or a summary | ChatGPT |
| A brief that mixes CRM data with other sources | ChatGPT |
| Logging every email and meeting | Your CRM's email and calendar sync |
| A follow-up three days after each demo | A workflow in your CRM |
| Changing hundreds of records | Your CRM's import or bulk edit |

Call notes are a good example. You could paste a transcript into ChatGPT after every call, but you'll stop doing it by week two. A CRM that writes them for you is a lot better. In Omniscient, Pro does this from your Google Meet, Zoom, and Teams transcripts, and suggests updates for the deal too:

![Call notes in Omniscient from a Google Meet transcript, with a summary, what was learned and next steps for each side](/assets/blog/product/call-notes.webp "Notes that are ready without a prompt")

I'd use both. Let the CRM keep track of what happened, and use ChatGPT to think about it. If you want to know more about the CRM side, read our post on [AI CRMs](/blog/what-is-an-ai-crm/).

## Fixes for common problems

Something not working? It's probably one of these:

- **ChatGPT gives you a generic answer:** The connector is probably off. Click + in the chat, pick your CRM, and use its name in your prompt.
- **It can't find a record you know is there:** See if you can open that record in the CRM with the same login. If you can, try searching for the company's website instead of its name.
- **You can't install the plugin:** An admin may have to allow it first, in your CRM or in ChatGPT.
- **It's connected to the wrong workspace:** Disconnect, connect again, and pick the right one when you sign in.
- **A number looks wrong:** Ask "which records did you use?" and open two of them. If your CRM's report counts things in a different way, trust the report.

## Should you connect ChatGPT to your CRM?

I think so. It takes a few minutes, and it's just nice to ask about your deals in normal words. Stick to read-only questions for the first week. Once you trust the answers, let it start adding notes.

If you try it and ChatGPT doesn't have much to say, your CRM is probably empty. In that case, you need a CRM that fills itself in. [Omniscient](/) saves your emails and meetings to the right customer for you, and it [works inside ChatGPT, Claude, and Cursor](/product/mcp/) on every plan. It [starts at $39 a seat a month](/pricing/), billed yearly, and that comes with 750 verified contacts a month.

```faq
Q: Can ChatGPT connect to my CRM?
A: Yes, if your CRM has a ChatGPT plugin or an MCP server. HubSpot, Attio, Pipedrive, Close, folk and Omniscient all do. You sign in with your CRM account and pick what ChatGPT can see and change.
Q: Can ChatGPT replace a CRM?
A: No. ChatGPT is good at answering questions and writing messages, but your team still needs one shared place for contacts, deals and history. That's the CRM.
Q: Do I need a paid ChatGPT plan to use it with my CRM?
A: It depends on how you connect. To add Pipedrive with its address, Pipedrive says you need a Pro, Business, Enterprise or Edu plan. For plugins, open the plugin's page while you're signed in and see if it lets you install it.
Q: Can ChatGPT delete records in my CRM?
A: It depends on the CRM. With HubSpot, it can't. With Close, it can only do that if you give it the Write destructive permission. If you're not sure, start with read only.
Q: Is my CRM data used to train ChatGPT?
A: HubSpot says connector data isn't used for training on ChatGPT Business, Enterprise and Education plans. On Free, Go, Plus and Pro, you can opt out in ChatGPT's settings. Do that before you connect real customers.
```

```cta
Want a CRM that fills itself in and works inside ChatGPT? Try Omniscient free for 14 days.
```
