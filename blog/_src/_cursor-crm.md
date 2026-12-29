---
title: "How to Use Your CRM From Cursor? (2027)"
slug: cursor-crm
target_keyword: "cursor crm"
meta_description: "Connect your CRM to Cursor with one config file, then ask who reported a bug, who wanted a feature and who to email when it ships. Setup, prompts and limits."
type: how-to
topic: crm
updated: 2026-12-27
summary: "For founders and engineers who sell: connect your CRM to Cursor, find out who a bug hurts, and tell the right customers when it's fixed."
---

# How to Use Your CRM From Cursor? (2027)

You're fixing a timezone bug. It's a small one, twenty lines, and while the tests run you remember that somebody complained about exactly this on a call in October. Somebody important, possibly. You'd have to open the CRM, search "timezone", scroll through notes, and lose the thread of what you were doing.

So you don't. The fix ships, nobody tells the customer, and in March they leave for a tool "with better calendar support".

That's the case for putting your CRM inside Cursor. It has little to do with updating deal stages from a code editor, which would be an odd hobby. It's for the moment when you're holding the code and need to know about the people.

**To use your CRM from Cursor, add your CRM's MCP server to Cursor, either with an "Add to Cursor" button or a few lines in `mcp.json`, and sign in. Cursor's agent can then search records, read notes and, if you allow it, write back. It works with Attio, Close, Twenty, Omniscient and other CRMs that have a remote MCP server.**

## Who This Is For

Honestly, a narrow group. If you live in Gmail and Zoom, connect your CRM to Claude or ChatGPT and skip this page.

It's for people who sell and build in the same week: technical founders, solutions engineers, the developer who also handles support on Fridays. As the example, say you and a co-founder make scheduling software for physiotherapy clinics. You've got 62 clinics, no sales team, and Cursor open ten hours a day.

## Set It Up

First, find your CRM's server address. These are the ones we checked:

| CRM | Address for Cursor | How you sign in |
|---|---|---|
| Omniscient | `https://app.tryomniscient.com/api/mcp` | Approve page, or an API key |
| Attio | `https://mcp.attio.com/mcp` | Attio login, no key |
| Close | `https://mcp.close.com/mcp` | Close login. There's an "Add to Cursor" button too |
| Twenty | `https://your-workspace.twenty.com/mcp` | Twenty login, or an API key |

If you use HubSpot, it has a [page for developer tools](https://developers.hubspot.com/ai-tools/mcp) that lists Cursor. For any other CRM, search its help center for "MCP".

### The quick way

Some vendors have an **Add to Cursor** button. With Close, you press it, click Install when Cursor shows the server, then Connect. Your browser opens, you pick your organization and how much access to give, and press Allow.

### The config file way

Everything else goes in a small file called `mcp.json`. You have two places to put it, and it matters which one you choose:

- `~/.cursor/mcp.json` in your home folder works in every project you open.
- `.cursor/mcp.json` inside a project works in that project only.

For a CRM, use the first. Your customers don't belong to one repository, and a file in the project may get committed and shared with everyone who clones it.

Here's the whole thing, with Omniscient as the example. Swap in your own address:

```
{
  "mcpServers": {
    "crm": {
      "url": "https://app.tryomniscient.com/api/mcp"
    }
  }
}
```

Save it, restart Cursor, and connect when it asks you to sign in. Naming it `crm` pays off later, because you can write "check the CRM" in a prompt and the agent knows what you mean.

If your CRM only takes an API key, there's a `headers` field for that. Pick the login if you have a choice. A key in a text file is the kind of thing that ends up in a screenshot.

```callout
Cursor is part of SpaceX now, and its help pages have started to forward to a new home under Grok Build. If a menu looks different from what you read somewhere, that's probably why. The config file above is from Cursor's own guide, read on December 27, 2026.
```

### For the whole team

An admin can set up a server once from Cursor's dashboard, so nobody has to edit files. People still sign in themselves.

## First Question to Ask

Try something you know the answer to:

> Use the CRM. Which workspace am I in, and what do we have on Oakfield Physio?

If it finds the clinic and gets the contact right, you're connected. If it starts reading your source code to find "Oakfield", say "in the CRM" again. Cursor's agent reaches for files first, bless it.

## Five Things Worth Asking From Cursor

These are the ones where having the code and the customers in one place changes the answer.

### 1. Who does this bug hurt?

> We're fixing appointments that shift by an hour when a clinic and a patient are in different timezones. Search the CRM notes and emails for anyone who described this, even if they called it something else. List the clinic, the date and the sentence.

"Even if they called it something else" is the part that makes this work. Customers don't say timezone bug. They say "Mrs. Patel turned up at nine and we had her at ten."

### 2. Is this worth building?

> Before I start on the waitlist feature: who asked for something like it in the last six months? Group them by customer or prospect, and tell me what they wanted it to do.

Say it finds four clinics, and three of them describe the same thing: a text to the next person when somebody cancels. That's a much smaller feature than the one on your roadmap. Good thing you asked before Tuesday instead of after.

### 3. Who should hear that it shipped?

> Read the diff on this branch. In plain words, what changed for a clinic? Then find the people in the CRM who asked for it and draft a two-sentence email to each. Don't send or save anything.

This is my favorite of the five. The agent has read the change, so the email says what's true, and the person who gets it feels remembered.

### 4. What does this customer have set up?

> I'm on the Oakfield import script. What did we agree with them about the old appointment data? Quote the note.

A lot of custom work goes wrong because the person writing the script wasn't on the call. Ask for the quote so you're reading their words and not a summary of a summary.

### 5. Help me build the integration

> Look at the real fields on a deal in the CRM, then write a typed client for the ones we use. Flag any field that's usually empty.

If you're writing code against your CRM's API, letting the agent see a few live records first saves you from inventing fields that don't exist.

![Which questions to ask in Cursor and which to ask in the CRM](/assets/blog/cursor-crm/where-to-ask.svg)

## A Rule File So You Don't Repeat Yourself

After a few days you'll notice you keep typing the same warnings. Put them in a rules file in Cursor once. Here's one to copy:

```graphic
kind: rows
# CRM rules for the agent
Reading | [+ Go ahead] | Search notes and emails when I mention a customer
Quoting | [= Always] | Give the date and the exact sentence, with the record's name
Writing | [~ Show me first] | Print the note or change and wait for "yes"
Emails | [- Draft only] | Never send, and never add anyone to a list
Code | [- Keep out] | No real names, emails or notes in code, tests or commit messages
```

The last line is the one people forget. An agent that has just read forty customer notes will happily use one as test data. `patient_name = "Mrs. Patel"` in a public repository is a bad morning.

## How Much Access to Give It

Start with read only if your CRM offers it. In [Omniscient](/product/mcp/) you choose read only, or read and write, when an owner or admin approves the connection. Close has three levels: read, write safe, and one that can also edit and delete.

For the uses above, reading covers four out of five. I'd leave writing off for the first two weeks and see if you miss it.

There's a second reason to be careful here. Cursor's agent can run commands and change files, and your CRM is full of text that strangers wrote: emails, form entries, a support message with something pasted in. If one of those contains instructions, you don't want an agent that reads them and also has the keys to everything. Approve actions one by one when a chat has CRM text in it.

## What It Won't Do Well

- **Pipeline work.** You can move a deal from Cursor. You'll enjoy it more in the CRM, where you can see the board.
- **Anything on a schedule.** "Email me quiet deals each Monday" belongs in a CRM workflow, where the whole team can see it and somebody else can fix it when you're away.
- **Fill gaps.** If the October call was never written down, there's nothing to find. This is where most setups disappoint, and it isn't Cursor's fault.

That last one is the reason we built [Omniscient](/) the way we did (it's our product, so season to taste). It connects to your Gmail or Outlook and your calendar, puts each conversation on the right company, and keeps facts next to the sentence they came from. When you ask from Cursor who complained about timezones, there's something to read:

![A company record in Omniscient with a brief and three facts, each with the customer's own sentence and how long ago they said it](/assets/blog/product/company-record.webp "Each fact keeps the sentence it came from, which is what you want to quote in a pull request")

If you'd rather own the code of your CRM as well, look at Twenty. It's open source, you can host it yourself, and its server can even change the data model. Two developers with opinions will have a lovely time.

For the times you're in a browser and not an editor, Omniscient's Chrome extension shows the same people, deals, and notes in a side panel.

![The People tab of the Omniscient side panel, listing people in the CRM](/assets/blog/product/extension-people-tab.webp "Your CRM in a side panel")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=cursor-crm&start=crm
```

## Conclusion

Put your CRM in your home folder's `mcp.json`, sign in with read access, and ask one question before your next bug fix: who told us about this?

Then email that person when it ships. It takes a minute, and hardly anyone does it.

```faq
Q: Can Cursor connect to a CRM?
A: Yes, if the CRM has an MCP server. Add its address to mcp.json or use the vendor's Add to Cursor button, then sign in. Attio, Close, Twenty and Omniscient all publish an address.
Q: Where is the mcp.json file in Cursor?
A: The one for every project is ~/.cursor/mcp.json in your home folder. The one for a single project is .cursor/mcp.json inside that project.
Q: Is it safe to connect customer data to a code editor?
A: Give it read access, sign in with your own account, approve actions one at a time and keep real customer details out of code and commits. Check your own privacy rules too, especially in health or finance.
Q: Do I need Cursor to use my CRM with AI?
A: No. If you don't write code, Claude or ChatGPT is a better home for it. Cursor makes sense when the question involves both the code and the customer.
Q: Can Cursor build an integration with my CRM?
A: It can write most of the code. Give it your CRM's API documentation and let it look at a few live records first, so it uses fields that exist.
```

```cta
Give your agent customer notes worth reading. Try Omniscient with your own inbox.
```
