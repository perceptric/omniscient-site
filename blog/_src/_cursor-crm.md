---
title: "How to Use Your CRM From Cursor? (2027)"
slug: cursor-crm
target_keyword: "cursor crm"
meta_description: "Connect your CRM to Cursor with one config file, then ask who reported a bug, who wanted a feature and who to email when it ships. Setup, prompts and limits."
type: how-to
topic: crm
updated: 2026-12-30
summary: "For founders and engineers who sell: connect your CRM to Cursor, find out who a bug hurts, and tell the right customers when it's fixed."
---

# How to Use Your CRM From Cursor? (2027)

When your CRM is connected to Cursor, you can find out which customers reported a bug while you're fixing it, and tell them once it's solved. You don't have to leave your editor or search through old notes to do it.

This guide shows you how to connect a CRM with a button or a short config file. You'll also get five prompts that use your code and customer data together, rules for the agent to follow, and advice on how much access to give it.

**To use your CRM from Cursor, add your CRM's MCP server to Cursor, either with an "Add to Cursor" button or a few lines in `mcp.json`, and sign in. Cursor's agent can then search records, read notes and, if you allow it, write back. It works with Attio, Close, Twenty, Omniscient and other CRMs that have a remote MCP server.**

## Who This Is For

This setup helps people who both build the product and talk to customers: technical founders, solutions engineers and developers who also handle support. If you don't write code, connecting your CRM to Claude or ChatGPT will suit you better.

The examples below use one small company. Say you and a co-founder make scheduling software for physiotherapy clinics. You have 62 clinics as customers and no sales team, and you spend most of the day in Cursor.

## Set It Up

First, find your CRM's server address. These four publish one:

| CRM | Address for Cursor | How you sign in |
|---|---|---|
| Omniscient | `https://app.tryomniscient.com/api/mcp` | Approve page, or an API key |
| Attio | `https://mcp.attio.com/mcp` | Attio login, no key |
| Close | `https://mcp.close.com/mcp` | Close login. There's an "Add to Cursor" button too |
| Twenty | `https://your-workspace.twenty.com/mcp` | Twenty login, or an API key |

If you use HubSpot, it has a [page for developer tools](https://developers.hubspot.com/ai-tools/mcp) that lists Cursor. For any other CRM, search its help center for "MCP".

### Connect with a button

Some vendors have an **Add to Cursor** button. With Close, you press it, click Install when Cursor shows the server, then Connect. Your browser opens, you pick your organization and how much access to give, and press Allow.

### Connect with a config file

For other CRMs, you add the address to a small file called `mcp.json`. It can go in two places:

- `~/.cursor/mcp.json` in your home folder works in every project you open.
- `.cursor/mcp.json` inside a project works in that project only.

The home folder is the better choice for a CRM, because you'll want your customer data in every project. A file inside a project may also get committed and shared with everyone who clones it.

Here's the full file, with Omniscient as the example. Replace the address with your own:

```
{
  "mcpServers": {
    "crm": {
      "url": "https://app.tryomniscient.com/api/mcp"
    }
  }
}
```

Save it, restart Cursor, and connect when it asks you to sign in. The name `crm` is worth keeping, because you can then write "check the CRM" in a prompt and the agent knows which server you mean.

If your CRM only takes an API key, there's a `headers` field for that. Choose the login if you have both options. A key stored in a text file is easier to share by accident.

```callout
Cursor is now part of SpaceX, and its help pages have started to forward to a new home under Grok Build. If a menu looks different from an older tutorial, that may be the reason. The config file above is from Cursor's own guide, read on December 27, 2026.
```

### Set it up for a team

An admin can add a server once from Cursor's dashboard, so nobody else has to edit files. Each person still signs in with their own account.

## Test the Connection

Start with a question you already know the answer to:

> Use the CRM. Which workspace am I in, and what do we have on Oakfield Physio?

If it finds the clinic and names the right contact, you're connected. If it searches your source code for "Oakfield" instead, repeat the request and add "in the CRM". Cursor's agent is made for code, so it helps to say clearly where it should look.

## Five Useful Things to Ask From Cursor

These prompts work well in Cursor because the answer depends on both your code and your customers.

### 1. Who does this bug affect?

> We're fixing appointments that shift by an hour when a clinic and a patient are in different timezones. Search the CRM notes and emails for anyone who described this, even if they called it something else. List the clinic, the date and the sentence.

The phrase "even if they called it something else" matters most here. Customers may not use the technical term. They might write "Our patient arrived at nine, but the calendar said ten", and a search for "timezone" wouldn't find that.

### 2. Is this feature worth building?

> Before I start on the waitlist feature: who asked for something like it in the last six months? Group them by customer or prospect, and tell me what they wanted it to do.

Say it finds four clinics, and three of them describe the same need: a text message to the next patient when somebody cancels. That could be much smaller than the feature you had planned, and you'd learn it before you write any code.

### 3. Who should hear that it shipped?

> Read the diff on this branch. In plain words, what changed for a clinic? Then find the people in the CRM who asked for it and draft a two-sentence email to each. Don't send or save anything.

The agent has read the change itself, so the draft can describe exactly what's different. The people who asked also learn that you listened, which is a good reason for a short personal email.

### 4. What did we agree with this customer?

> I'm on the Oakfield import script. What did we agree with them about the old appointment data? Quote the note.

Custom work can go wrong when the person writing the script wasn't on the call. Asking for the quote lets you read the original wording and check any detail the summary might have changed.

### 5. Which fields should the integration use?

> Look at the real fields on a deal in the CRM, then write a typed client for the ones we use. Flag any field that's usually empty.

If you're building on your CRM's API, let the agent look at a few live records first. It will then use field names that exist, and you'll find out early which ones are too empty to rely on.

![Which questions to ask in Cursor and which to ask in the CRM](/assets/blog/cursor-crm/where-to-ask.svg)

## Add Rules for the Agent

You may find yourself adding the same instructions to every prompt. You can save them once in a rules file in Cursor. Here's a set to start with:

```graphic
kind: rows
# CRM rules for the agent
Reading | [+ Allowed] | Search notes and emails when a prompt mentions a customer
Quoting | [= Always] | Give the date and the exact sentence, with the record's name
Writing | [~ Show me first] | Print the note or change and wait for "yes"
Emails | [- Draft only] | Never send, and never add anyone to a list
Code | [- Keep out] | No real names, emails or notes in code, tests or commit messages
```

The last rule protects your customers' privacy. An agent that has just read forty customer notes may use one of them as test data, and a patient's name could then end up in a public repository.

## How Much Access to Give It

Start with read only if your CRM offers it. In [Omniscient](/product/mcp/), the approval page shows what the connection may do, such as "Search and read companies, people and opportunities" or "Add and update records". You can leave it on read only and switch on changes later. Close has three levels: read, write safe, and one that can also edit and delete.

All five uses above work with read access. Try that for the first two weeks, and add writing only if you find you need it.

There's also a security reason to be careful. Cursor's agent can run commands and change files, and your CRM contains text written by people outside your company, such as emails, form entries and support messages. A message like that could include hidden instructions for an AI. When a chat has CRM text in it, approve each action separately so you can see what the agent is about to do.

## What Works Better Outside Cursor

- **Managing your pipeline:** You can move a deal from Cursor, but it's easier in the CRM, where you see the whole board.
- **Anything on a schedule:** A task such as "Email me quiet deals each Monday" belongs in a CRM workflow. The whole team can see it there, and a colleague can change it when you're away.
- **Finding what was never saved:** If a call wasn't written down, the agent has nothing to search. That leads to thin answers, so check that your emails and calls reach the CRM.

## Which CRM Works Best With Cursor?

If you already have a CRM with an MCP server, stay with it and see how far it gets you. If you're choosing one, these two take different approaches.

### Omniscient

[Omniscient](/) is an agentic CRM for B2B teams. It reads your email and calendar, files each conversation under the right company and deal, and has an AI agent called Otto for call notes and drafts. Its MCP server has more than 80 tools, so Cursor can search the CRM, read a thread and, if you allow it, change a record.

For a founder in an editor, the useful part is that customer conversations are already in there, with the original wording. You don't have to log a message first to be able to ask about it.

#### Connecting it to Cursor

Put `https://app.tryomniscient.com/api/mcp` in the config file from earlier, or copy the address from Settings, under Developers. Restart Cursor and sign in. An approval page opens in your browser with the list of things the connection may do, and you press Allow.

![The MCP server address in Omniscient's developer settings, with a copy button next to it](/assets/blog/product/mcp-address.webp "The address to paste into mcp.json")

Switches decide what the connection can read and what it can change. For the first two weeks, leave the writing switches off. Cursor can then answer all five prompts in this guide and can't edit a record. With writing on, it can update up to 100 records at once and send up to 20 emails an hour, so turn on only the parts you need.

#### Finding who a bug affects

Your connected inbox is read from 1 week to 1 year back, and new mail arrives every few minutes. Say a clinic wrote in October, "Our patient arrived at nine, but the calendar said ten." The email sits on that clinic's record with its date. When you ask Cursor who described the timezone bug in other words, it can search by meaning and return the clinic, the date and the sentence.

#### Reading what a customer needs before you build

Each company also has a brief by Otto, with facts such as next step, timeline and open question. In the record below, Lumen Health asked, "We use Okta for everything. Is SAML available on the Enterprise plan?" If you were about to write the single sign-on code, that sentence tells you which provider to test first.

![The Lumen Health record in Omniscient with a brief and three facts, each with the customer's own sentence and how long ago they said it](/assets/blog/product/company-record.webp "The open question names Okta, so you can quote it in the pull request")

#### Telling people it shipped

Ask Cursor to draft the email to each clinic that wanted the feature, and read the drafts yourself. You can also add those people to a list in Omniscient and send from a workflow. Each email then goes out from your own address in their working hours, and you see who replied in the Inbox.

To add one person who isn't saved yet, open their LinkedIn profile or their clinic's website with the Chrome extension on. The panel's People tab also lists the customers you already have, with a search box.

![The People tab of the Omniscient side panel in Chrome, with a search box and eight saved people](/assets/blog/product/extension-people-tab.webp "Saved people in the browser, for when you aren't in the editor")

Here are Omniscient's main features for a technical founder:

- **MCP server (Starter):** more than 80 tools for Cursor, Claude and ChatGPT, at up to 600 calls a minute
- **API and webhooks (Starter):** REST at 600 requests a minute for each key, and events such as `opportunity.stage_changed`
- **Email and calendar sync (Starter):** Gmail, Outlook or IMAP, with 1 inbox on Starter and 3 on Growth
- **Custom objects (free):** up to 50 objects, so you could add Feature requests and link each one to a clinic
- **Issue trackers (Starter):** Linear and Jira can be connected, and a workflow step can send something to them
- **Call notes (AI add-on):** written from Google Meet, Zoom or Teams transcripts, with no bot in the call
- **New contacts (Starter):** 100 people with verified work emails a month, or 1,000 on Growth

**Pros**

- **Emails are there to search:** Two busy founders don't need to log messages by hand, because connected inboxes are read every few minutes.
- **Switches for reading and changing:** You can let the agent search without letting it edit anything.
- **Sign in with a login or a key:** Both work in Cursor.

**Cons**

- **Closed source:** You can use the API and webhooks, but you can't change the CRM's code or host it yourself.
- **Call notes cost extra:** They need the AI add-on, at $20 a month for each person. Starter is $19 a month for the whole team, while Twenty's cloud version starts at $9 a seat.
- **One inbox on Starter:** If you and your co-founder both email customers, you'd need Growth to connect both addresses.
- **A small free plan:** It has the CRM, the Chrome extension and 25 contacts. MCP and email sync need a paid plan, and the 14-day trial asks for a card.

It's a good fit for founders who want customer emails searchable from Cursor and who also need to find new customers. Two people pay $109 a month on Growth with the AI agent for both, which covers two inboxes, call notes and 1,000 new contacts a month. If you'd rather own the code, look at Twenty next.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=cursor-crm&start=crm
```

### Twenty

Twenty is an open source CRM. You can host its Pro plan yourself for free or use the cloud version, and you can add as many custom objects and fields as you like. Its MCP server can change the data model as well as the records, so you could ask Cursor to add a field.

**Pros**

- **You control the code:** Developers can adapt the CRM to their own product.
- **Low cost:** Pro is free to self-host, and the cloud version starts at $9 per user a month, billed yearly.

**Cons**

- **Self-hosting takes work:** Updates, backups and security become your job.
- **Detailed permissions cost more:** Control over who sees each record starts on Organization, at $19 per user a month, billed yearly.
- **Broad access needs care:** Because the server can change the data model, review each action before you approve it.

Choose Twenty if you want to own and shape your CRM. If you'd rather not maintain another system, use its cloud version or another hosted CRM. Two people pay $18 a month on the cloud Pro plan, billed yearly.

## Conclusion

Add your CRM to `mcp.json` in your home folder, sign in with read access, and ask one question before your next bug fix: who told us about this?

When the fix ships, send that person a short email. It takes a minute, and it's a kind way to show them that their feedback made a difference.

```faq
Q: Can Cursor connect to a CRM?
A: Yes, if the CRM has an MCP server. Add its address to mcp.json or use the vendor's Add to Cursor button, then sign in. Attio, Close, Twenty and Omniscient all publish an address.
Q: Where is the mcp.json file in Cursor?
A: The one for every project is ~/.cursor/mcp.json in your home folder. The one for a single project is .cursor/mcp.json inside that project.
Q: Is it safe to connect customer data to a code editor?
A: Give it read access, sign in with your own account, approve actions one at a time and keep real customer details out of code and commits. Check your own privacy rules too, especially in health or finance.
Q: Do you need Cursor to use a CRM with AI?
A: No. If you don't write code, Claude or ChatGPT is a better choice. Cursor makes sense when the question involves both the code and the customer.
Q: Can Cursor build an integration with your CRM?
A: It can write most of the code. Give it your CRM's API documentation and let it look at a few live records first, so it uses fields that exist.
```

```cta
Connect one inbox to Omniscient, paste one address into Cursor, and ask who reported that bug.
```
