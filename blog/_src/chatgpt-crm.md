---
title: "How to Use ChatGPT With Your CRM? (2027)"
slug: chatgpt-crm
target_keyword: "chatgpt crm"
meta_description: "Connect ChatGPT to HubSpot, Attio, Pipedrive, Close, folk or Omniscient. Follow the setup steps for each CRM, then copy 10 prompts for deals, calls and data."
type: how-to
topic: crm
summary: "How to connect ChatGPT to six popular CRMs, 10 prompts to copy, and the settings that keep your customer data safe."
published: 2026-12-28
updated: 2026-12-28
---

# How to Use ChatGPT With Your CRM? (2027)

You can use ChatGPT with your CRM by connecting the two, so ChatGPT reads your live records and saves updates for you. Most popular CRMs now support this. You find your CRM in ChatGPT's plugin directory, sign in, choose what ChatGPT may do, and start asking questions.

Before these connections existed, people exported a list of deals and pasted it into the chat. The answer was already out of date by the afternoon. With a live connection, you can ask "which of my deals close this month?" on Monday and again on Thursday, and get the current list both times.

In this guide, we show you how to connect ChatGPT to HubSpot, Attio, Pipedrive, Close, folk and Omniscient. After that, you'll find 10 prompts to copy and a short list of settings to check first.

```callout
The steps come from each vendor's own help pages, read on December 27, 2026. ChatGPT's menus change often, so you may see "Apps" where a guide says "Plugins".
```

## What can ChatGPT do with your CRM?

**ChatGPT can look up records, sum up a customer's history, draft messages, and create or update records, as long as your CRM allows it and you have permission.**

The connection uses MCP, the Model Context Protocol. MCP is an open standard that lets AI apps use other software. Your CRM offers a set of tools, such as "search deals" or "add a note", and ChatGPT picks the right one for your request.

![How ChatGPT works with your CRM in four steps: you ask in plain words; ChatGPT calls your CRM through its plugin or MCP server; the CRM checks your permissions and sends back live records; you approve any change before it saves](how-it-works.svg "One question, four steps")

ChatGPT is most useful for work that needs both your CRM data and some writing or thinking:

- **Before a call:** It reads the notes, emails and open deals for an account and writes a one-page brief.
- **After a call:** You paste in your rough notes, and it saves a clean version on the right deal.
- **During a pipeline review:** It finds deals with no next step, or deals that nobody has touched for two weeks.
- **On a quiet afternoon:** It finds contacts with missing job titles so you can fill them in.

Your CRM is still the place where the records live. ChatGPT is a second way to reach them.

## Which CRMs work with ChatGPT?

The six CRMs in this guide all have an official connection. What differs is how you add it and what it can change:

| CRM | How you connect | What ChatGPT can change | CRM plan you need |
|---|---|---|---|
| HubSpot | Plugin directory | Create and update records, no deleting | Any plan |
| Attio | Plugin directory | Create and update records | Any plan |
| Pipedrive | Plugin directory or server address | Create and update records | Any plan |
| Close | Plugin directory | You choose: read, write or delete | Any plan |
| folk | Server address | Create and update records | Any plan |
| Omniscient | Server address | You choose: read only, or read and write | Any plan |

If your CRM isn't in the table, search for its name in ChatGPT's plugin directory. If nothing comes up, search the CRM's help center for "MCP". Many vendors have a server address even when they don't have a plugin.

## How to connect ChatGPT to your CRM

There are two ways to connect. A plugin takes about three clicks. A server address takes a little longer, because you have to turn on a ChatGPT setting first.

![Two ways to connect ChatGPT to a CRM. A plugin suits HubSpot, Attio and Close: search, connect and sign in. A server address suits folk and Omniscient: turn on developer mode, paste the address, then sign in](ways-to-connect.svg "Start with the plugin directory")

### HubSpot

HubSpot's connector works on every HubSpot plan. If you're not a Super Admin, one has to approve the connector before you can use it, so send that request first.

```steps
1. Open the directory: In ChatGPT's left sidebar, click Plugins, then search for HubSpot.
2. Install it: Click Install plugin, then Continue to HubSpot.
3. Sign in: Log in and choose the HubSpot account you want to use.
4. Pick permissions: Select what ChatGPT may see and change, then click Connect App.
```

Two limits are worth knowing. ChatGPT can create or update 10 HubSpot records at a time, and it can't delete anything. HubSpot also suggests including the word "HubSpot" in your prompts, because this turns the connector on automatically. You can read the full list of supported records in [HubSpot's guide](https://knowledge.hubspot.com/integrations/connect-your-hubspot-account-to-chatgpt).

### Attio

Open Apps in ChatGPT, search for Attio and click Connect. Sign in with Attio, select your workspace and click Confirm. The connection has the same access you have, so ChatGPT only sees what you can see.

The [Attio plugin](https://attio.com/apps/chatgpt) also comes with ready-made skills for meeting prep, pipeline reviews and follow-ups. One of them, `/end-of-day`, checks the day's calls and emails against your pipeline and suggests updates.

### Pipedrive

Pipedrive is listed in ChatGPT's directory, and its [MCP page](https://www.pipedrive.com/en/features/mcp-server) says every plan is included. Usage counts toward the token limit of your Pipedrive plan.

If you'd rather add it by address, Pipedrive's [ChatGPT guide](https://support.pipedrive.com/en/article/mcp-chatgpt) explains how. You need a Pro, Business, Enterprise or Edu ChatGPT plan with developer mode turned on:

```steps
1. Turn on developer mode: In ChatGPT's settings, open Security and login, scroll down and enable Developer mode.
2. Create the plugin: Go to Plugins, click +, and name it Pipedrive MCP.
3. Paste the address: In the Connection field, enter https://mcp.pipedrive.ai/mcp and click Create.
4. Approve access: Review the permissions in the Pipedrive window and click Allow and install.
```

### Close

Search for Close in the plugin directory, where it's listed as Close CRM for ChatGPT, and click Connect. After you sign in, [Close asks how much ChatGPT may do](https://help.close.com/integrations/chatgpt):

- **Read** only shows your data.
- **Write safe** also creates new records, such as notes, tasks and email drafts.
- **Write destructive** also edits and deletes existing records.

Start with Write safe. ChatGPT can then add a note after a call, but it can't overwrite a field by mistake. If you used the older Close CRM GPT, switch to the plugin, which replaces it.

### folk

folk uses a server address. In ChatGPT, open Settings, then Apps, then Advanced settings, and turn on Developer mode. Select Add Connector, enter `https://mcp.folk.app/mcp` and sign in to folk. The connection is included in [every folk plan](https://www.folk.app/pricing).

### Omniscient

Omniscient is an agentic CRM for the whole sales motion, from finding a lead to closing the deal. Every plan can connect to ChatGPT, and you set it up with one address:

```steps
1. Turn on developer mode: Use the same ChatGPT setting as for Pipedrive and folk.
2. Paste the address: Add a new connector and enter https://app.tryomniscient.com/api/mcp.
3. Sign in: An owner or admin of your workspace signs in and approves the connection.
4. Choose access: Pick read only, or read and write. You can turn it off at any time.
```

ChatGPT can then search your CRM, open a record, update a field and add a note. The record itself looks like the one below. It keeps what customers said in their own words, so ChatGPT has real sentences to work from instead of a short status field:

![The Lumen Health record in Omniscient with a brief at the top and three facts, each with the customer's own words and how long ago they said them](/assets/blog/product/company-record.webp "A company record in Omniscient")

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=chatgpt-crm&start=crm
```

## 10 ChatGPT prompts for your CRM

Replace the words in brackets with your own. Start with the first three, because they only read your data and can't change anything.

**Check the connection**

1. "Which [CRM] workspace am I connected to? Find [company] and tell me what we know about them."

**Look things up**

2. "In [CRM], show my open deals that close this month, sorted by amount. Mark the ones with no next step."
3. "Which of my open deals have had no email or meeting in the last 14 days? List the owner and the last thing that happened."

**Prepare and follow up**

4. "I'm meeting [company] at [time]. Read our notes, emails and open deals, then write a one-page brief. End with three questions I should ask."
5. "Here are my notes from today's call with [company]: [notes]. Add a clean summary to the deal. Show it to me before you save it."
6. "Draft a follow-up email to [person]. Use what we agreed on the last call, and keep it under 120 words."

**Find patterns**

7. "Read the notes on the last 10 deals we lost. What reasons come up more than once? Quote the notes."
8. "Which objections about price came up this month, and in which deals?"

**Clean up**

9. "Find contacts at [company] with no job title. List them, but don't change anything."
10. "Show me open deals with a close date in the past. Suggest a new date for each and wait for my OK."

Prompts 5, 9 and 10 all tell ChatGPT to wait. This habit is worth keeping, because a wrong change in a CRM is easy to make and hard to notice later.

### How to write a better CRM prompt

A clear prompt names the record, the field and the action. Compare these two requests:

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

A web address or an email also helps the CRM match the right record. For example, [Attio's guide](https://attio.com/help/reference/how-to-guides/attio-mcp-prompts-and-best-practices) says that adding one lets Attio update an existing record instead of making a second one.

## How to keep your CRM data safe in ChatGPT

Your CRM holds names, emails and private notes, so spend ten minutes on these settings before you connect the whole team.

```graphic
kind: rows
# Check these before your team connects
Access | [= Start with read only] | Add write access once you trust the answers
Approvals | [= Ask every time] | HubSpot suggests setting write tools to Needs Approval
Training | [= Turn it off] | On personal plans, look under Settings, Data controls
People | [= Own logins] | Each person signs in, so each sees only their own records
Exit | [= Know the off switch] | You can disconnect from ChatGPT or from the CRM
```

Training is the one that people miss. According to [HubSpot's connector FAQ](https://knowledge.hubspot.com/integrations/frequently-asked-questions-ai-connectors), data from its connector isn't used for training on ChatGPT Business, Enterprise and Education plans. On the Free, Go, Plus and Pro plans, you have to opt out in ChatGPT's settings. If your team handles customer data every day, a business plan is the simpler choice.

You should also check who already has access. ChatGPT follows each person's CRM permissions. If a new hire can see every deal in the CRM, they can also ask ChatGPT for a list of every deal.

## When ChatGPT isn't the right tool

ChatGPT answers when you ask. It doesn't watch your inbox or write up a meeting you forgot about, unless you set that up yourself. For work that should happen every time, use the features inside your CRM.

| Job | Better place to do it |
|---|---|
| A one-off question or a summary | ChatGPT |
| A brief that mixes CRM data with other sources | ChatGPT |
| Logging every email and meeting | Your CRM's email and calendar sync |
| A follow-up three days after each demo | A workflow in your CRM |
| Changing hundreds of records | Your CRM's import or bulk edit |

For example, if you want notes from every call, a CRM that writes them for you saves more time than pasting transcripts into a chat. On Omniscient's Pro plan, the notes are written from your Google Meet, Zoom and Teams transcripts, along with suggested updates to the deal:

![Call notes in Omniscient from a Google Meet transcript, with a summary, what was learned and next steps for each side](/assets/blog/product/call-notes.webp "Notes that are ready without a prompt")

Many teams use both: the CRM records what happens, and ChatGPT helps them think about it. Our guide to [AI CRMs](/blog/what-is-an-ai-crm/) explains what to expect from the CRM side.

## Fixes for common problems

- **ChatGPT gives a general answer.** The connector is probably off. Click + in the chat, select your CRM, and include its name in the prompt.
- **It can't find a record you know exists.** Check whether you can open that record in the CRM with the same login. Then try the company's web address instead of its name.
- **You can't install the plugin.** An admin may have to allow it first, either in the CRM or in your ChatGPT workspace.
- **It connected to the wrong workspace.** Disconnect, connect again, and pick the right one when you sign in.
- **A number looks wrong.** Ask "which records did you use?" and open two of them. If your report counts deals in a different way, trust the report.

## Conclusion

Connecting ChatGPT to your CRM takes a few minutes, and the first benefit is simple: you can ask about your deals in plain words and get an answer from live data. Start with read-only questions this week, then let it add notes once you trust the answers.

If your CRM is mostly empty, ChatGPT won't have much to read. In that case, start with a CRM that fills itself in. [Omniscient](/) puts your emails and meetings on the right record, and [works inside ChatGPT, Claude and Cursor](/product/mcp/) on every plan, [from $39 a seat a month](/pricing/) billed yearly, with 750 verified contacts included.

```faq
Q: Can ChatGPT connect to my CRM?
A: Yes, if your CRM has a ChatGPT plugin or an MCP server. HubSpot, Attio, Pipedrive, Close, folk and Omniscient all do. You sign in with your CRM account and choose what ChatGPT may see and change.
Q: Can ChatGPT replace a CRM?
A: No. ChatGPT can answer questions and draft messages, but it needs a place where your team's contacts, deals and history are kept. The CRM is that shared record. ChatGPT works best as a second way to reach it.
Q: Do I need a paid ChatGPT plan to use it with my CRM?
A: It depends on the connection. To add Pipedrive by its server address, Pipedrive says you need a Pro, Business, Enterprise or Edu plan. For plugins in the directory, open the plugin's page while signed in to see if you can install it on your plan.
Q: Can ChatGPT delete records in my CRM?
A: That depends on the CRM. HubSpot's connector can't delete anything. In Close, ChatGPT can only delete records if you grant the Write destructive permission. If you're unsure, connect with read-only access first.
Q: Is my CRM data used to train ChatGPT?
A: HubSpot says connector data isn't used for training on ChatGPT Business, Enterprise and Education plans. On Free, Go, Plus and Pro, you can opt out in ChatGPT's settings. Check this before you connect real customer records.
```

```cta
Want a CRM that fills itself in and works inside ChatGPT? Try Omniscient free for 14 days.
```
