---
title: "Zoho CRM MCP: Features, Setup and 3 Alternatives"
slug: zoho-crm-mcp
target_keyword: "zoho crm mcp"
meta_description: "Zoho CRM has six kinds of MCP server and two places to find them. Which one to pick, how to connect Claude, Cursor or VS Code, and what to ask on day one."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Zoho CRM gives you five ready MCP servers and lets you build more. Here's which one to connect first, and the clicks for Claude, Cursor and VS Code."
---

# Zoho CRM MCP: Features, Setup and 3 Alternatives

If you'd like Claude or another AI app to work with your Zoho CRM, the first question is which server to connect. Zoho puts five ready-made ones in your account and lets you create your own. It also offers a separate product called Zoho MCP, which has a very similar name.

The choice takes some reading, but it gives you close control over what the AI can do. You can connect a server that only reads your records and leave the one that changes your page layouts switched off. This guide explains what each server does, how to connect one, a safe order for your first month, and three other CRMs to consider.

MCP is a standard way for AI apps to use other tools. A server is the connection point your AI app signs in to.

**Zoho CRM MCP is a set of servers from Zoho that let AI apps like Claude work with your CRM. Start with `crm-data-insights`, which is read only. You'll find it in Zoho CRM under Setup, then Developer Hub, then MCP for AI Agents. In Claude you can also add Zoho CRM from the directory.**

## Which Zoho CRM server should you use?

Each server covers one type of work, so you can match it to what a person needs to do.

```graphic
kind: rows
# The six kinds of Zoho CRM server
crm-data-insights | [+ Start here] | Reads records and fields, and changes nothing
crm-data-operations | [~ Week two] | Creates, updates and deletes records, in bulk too
crm-automation | [~ Admins] | Builds and edits workflow rules
crm-module-customisation | [~ Admins] | Changes modules, fields and page layouts
Global server | [- Use with care] | Has every tool, and you can't remove any of them
Custom server | [= Later] | Contains only the tools you choose
```

For each server you decide two things in Zoho: **which tools** it has, and **who** may connect to it. The global server is the exception, because its tools are fixed and you only choose who can use it.

Zoho also keeps an activity log for each server. That's one of the most useful parts of the setup. If a price changes on a deal and nobody remembers doing it, an admin can look at what went through the server.

You can connect more than one server at a time, and the AI picks the right one for each request.

### How is Zoho MCP different?

[Zoho MCP](https://www.zoho.com/mcp/) is a separate product for building servers that reach across Zoho's apps, such as CRM, Mail and Projects, along with hundreds of outside ones. Consider it if one question needs data from both your CRM and your help desk. If you only need the CRM, the servers above are ready to use and simpler to set up.

## How to set it up

### In Claude, from the directory

This is the quickest route. Open Claude's directory, search for **Zoho CRM**, click Connect and sign in.

Zoho keeps customer accounts in separate regions, and its Claude listing has a different address for each: United States, Europe, India, Australia, Canada, Saudi Arabia, Japan and the UAE. Choose the one your Zoho account belongs to. If you're not sure, look at the web address when you're logged in: `zoho.com`, `zoho.eu`, `zoho.in` and so on. The region is also the first thing to check if sign-in fails.

This listing comes with a wide set of tools, including deleting records and creating fields. Open its settings in Claude and block the ones you don't need before you start asking questions.

### In Claude, with the read-only server

This connects `crm-data-insights` and nothing else.

```steps
1. Find the server: In Zoho CRM, go to Setup, then Developer Hub, then MCP for AI Agents.
2. Copy its address: Choose crm-data-insights and copy the name and the server URL.
3. Add it to Claude: In Claude Desktop, go to Plugins, then Connectors, click Add and choose Add Custom Connector.
4. Paste and sign in: Paste the name and URL, click Add, and log in to your Zoho CRM organization.
```

It takes a little longer than the directory. In return, there are no tools to block afterward, since this server can't change or delete a record. For most teams it's the better way to begin.

### In Cursor and VS Code

On the same screen in Zoho, click **Install** next to a server and pick your editor from the list. The editor opens with the details filled in. Click Install there too, and sign in.

Keep the server addresses private. They belong to your organization, so store them the way you'd store any other access details.

## A four-week plan with an example

Say you distribute tiles, with two showrooms and six reps. You've used Zoho CRM for years, and the Deals page now has 87 fields, many of them unused. Adding one server a week gives you time to check the results before you allow more.

![A month with Zoho CRM MCP: read in week one, fix records in week two, add a rule in week three, share it in week four](/assets/blog/zoho-crm-mcp/month.svg)

### Week 1: read only

Connect `crm-data-insights` and ask the questions that normally take a lot of clicking.

> Which deals over $5,000 haven't changed in 30 days? Group them by rep and showroom. Give me the last note on each.

> Look at the Deals module. Which fields are empty on almost every deal from this year?

The first answer gives your reps a list of deals to follow up. The second shows which of the 87 fields you could retire. Compare a few results with the records themselves, so you know how far to trust the answers.

### Week 2: fix the records

Add `crm-data-operations` for yourself and one other person.

> Find contacts at the same company with slightly different company names, like "Hendricks Build" and "Hendricks Building Ltd". Show me the pairs. Don't change anything yet.

Review the pairs and approve them a few at a time. If a record is deleted by mistake, it goes to Zoho's recycle bin, where you can restore it.

### Week 3: add one rule

Connect `crm-automation` for the person who looks after your Zoho account.

> Create a workflow rule: when a deal stays in "Samples sent" for 10 days, create a task for the owner to call. Explain it to me before you save it.

Describing a rule in a sentence is easier than building it field by field, especially if you don't do it often. The last line of the prompt matters, because the explanation lets you spot a misunderstanding before the rule is live.

### Week 4: share it with the reps

Give the reps the read-only server and nothing more. They'll get the most from quick questions before a visit, such as "what did we last quote Hendricks?"

It's sensible to leave `crm-module-customisation` off until you've decided which fields to keep. When you do use it, have an admin review each change, and switch it off again afterward.

## Pros and cons of Zoho CRM MCP

**Pros**

- **A read-only server is ready to use:** You can let people ask questions without changing any records.
- **Access is set for each server:** Admins choose which tools a server has and who can connect to it.
- **There's an activity log:** You can look back at what happened through each server.
- **It can build workflow rules:** The automation server creates and edits rules from a plain request.
- **Deleted records can be restored:** They go to the recycle bin first.

**Cons**

- **You have to choose before you start:** Zoho asks you to compare several servers and pick one, which takes more reading than adding a single connector.
- **Names and menus vary:** Zoho's page for Claude, its page for editors and the menu in your account can use different words for the same thing. If a step looks different, look for anything called MCP in Setup.
- **Broad profiles give the AI broad access:** The AI can do what your Zoho profile allows. If everyone in your company is an administrator, everyone's AI has those rights too, so review the profiles first.
- **The plans aren't stated:** Zoho's MCP pages don't say which CRM editions include it. Look for "MCP for AI Agents" in your own Setup menu, and ask Zoho if it isn't there.

Zoho CRM MCP is a good choice for teams that already run on Zoho, above all those with an admin who can manage access. If you're still choosing a CRM and want AI connected with little setup, compare the options below.

## 3 Zoho CRM MCP alternatives

If your invoices and help desk are already in Zoho, there's a strong case for staying. These three are worth a look if you're picking a new CRM or want a simpler connection.

```tools
Tool | Domain | What it is | Plans with MCP | Best for
Omniscient | tryomniscient.com | An agentic CRM with lead finding and outreach | Starter and Growth | One address for the whole CRM
Zoho CRM | zoho.com | A CRM in a large family of business apps | Check your account | Teams already on Zoho
HubSpot | hubspot.com | Sales, marketing and service | Every plan | One connection across departments
Attio | attio.com | A CRM with a flexible data model | Every plan | Custom data with a simpler connection
```

### HubSpot

HubSpot keeps sales, marketing and service on one database, and its connector gives an AI app access to all three. It works on every HubSpot plan and connects in a few clicks. It can't delete records, which removes one common worry.

The main thing to check is the cost. The price goes up as you add seats and features, so work out the total for your team before you move. Our guide to [HubSpot CRM pricing](/blog/hubspot-crm-pricing/) goes through it plan by plan. HubSpot suits companies where marketing and service need the same customer records as sales.

### Attio

Attio lets you design your own record types, much as Zoho does. Its MCP server works on every plan, with a normal sign-in and no API key, and it can search, create and update records.

Attio is a CRM without a wider family of business apps, so your invoicing would stay in another tool. Custom record types also start on the Pro plan. It's a good fit for a team that wants to shape its own data and doesn't need the rest of the Zoho suite.

### Omniscient

[Omniscient](/) is an agentic CRM for B2B sales teams. It stores companies, people and deals, finds new customers, runs email and LinkedIn outreach, and has an AI agent called Otto. It has one MCP server, so the choice you make in Zoho between five servers becomes a few switches here.

**Week 1 in Omniscient.** Copy `https://app.tryomniscient.com/api/mcp`, paste it in Claude, ChatGPT or Cursor, sign in and press Allow. For a read-only start, leave the permission to change records off. [The server](/product/mcp/) has more than 80 tools, and your first question could stay the same: "Which deals over $5,000 haven't changed in 30 days? Group them by rep."

![The approval screen for connecting Claude to Omniscient, listing what it can read, update and add, with an Allow button](/assets/blog/product/connect-claude.webp "One approval in place of a choice between servers")

You can ask the same thing inside the CRM if you have the AI add-on. Otto names the deals, says what each buyer is waiting for, and offers a change with a Confirm button when an email shows that a field is out of date.

![Otto answering "Which deals need my attention this week?" with three deals, their amounts and stages, and a suggested new amount with a Confirm button](/assets/blog/product/otto-deals-this-week.webp "The week 1 question, asked inside Omniscient")

**Week 2, duplicates.** Companies created from email are matched by their web domain, so "Hendricks Build" and "Hendricks Building Ltd" become one record when both use the same domain. For older pairs, open one company, choose Merge and search for the other by name or domain. The history of both is kept. A merge can't be undone, so check each pair first. Deleted records can be restored for 30 days.

![The Merge window in Omniscient, with a search box for finding the duplicate of Lumen Health by name or domain](/assets/blog/product/merge-duplicate.webp "Merging two records, with the emails and notes of both kept")

**Week 3, the rule.** You'd add a "Samples sent" stage to your pipeline by hand. Then a [workflow](/product/workflows/) starts when a deal moves into it, waits 10 days, checks whether the buyer replied, and notifies the owner in the app and in Slack if they didn't.

**Week 4, the reps.** Before a showroom visit, a rep opens the builder's record and reads the brief, the last emails and the open deal. On LinkedIn or in Gmail, the Chrome extension shows the same history in a side panel.

Here are Omniscient's main features for a team leaving Zoho CRM:

- **Email and calendar sync (Starter):** Gmail, Outlook or IMAP, with 1 inbox for the team on Starter and 3 on Growth
- **Lead list (free):** people who fit your ideal customer, such as purchasing managers at Georgia home builders with over 50 employees. Starter brings up to 100 a month and Growth 1,000
- **More lead searches (AI add-on):** lists for other buyers, such as architects, typed to Otto
- **Outreach (Starter):** unlimited emails that stop when someone replies
- **Custom fields and objects (free):** add only the fields from your 87 that you still use
- **CSV import (free):** up to 5,000 rows a file, with each column matched to a field before it starts
- **Call notes (AI add-on):** written from Zoom, Google Meet and Teams transcripts
- **Forecast and targets (Starter):** by rep or team

Six reps pay [$69 a month on Growth](/pricing/), or $189 with Otto for everyone, and three of them can have their inbox connected.

Omniscient doesn't do invoicing, stock or a help desk. The tile company in our example would still need another tool to track its inventory, and Zoho's range of apps is a real advantage there. You can connect Zoho Books and Zoho Desk so that Otto can look things up in them, but invoices and tickets don't sync by themselves. It's also a newer product with a shorter track record than Zoho. Omniscient suits B2B teams that want lead finding, outreach and deals in one CRM with a single AI connection.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=zoho-crm-mcp&start=crm
```

## Conclusion

Zoho gives you more control over AI access than a single connector does, as long as you add it step by step. Go to Setup, Developer Hub, MCP for AI Agents, and connect `crm-data-insights` first. Use it for a week and check the answers against your records.

Once you're comfortable with the results, add one server and one person at a time. Each step will be easier to review that way, and your team will learn what to ask as they go.

```faq
Q: Does Zoho CRM have an MCP server?
A: Yes, several. Each organization gets a global server and four ready-made ones for reading, records, automation and customizing. You can also create your own.
Q: What's the difference between Zoho CRM MCP and Zoho MCP?
A: Zoho CRM MCP is a set of ready servers for the CRM. Zoho MCP is a separate product for building servers that reach many Zoho apps and outside tools.
Q: Can you connect Zoho CRM to Claude?
A: Yes. Add Zoho CRM from Claude's directory, or copy a server's URL from your Zoho Setup and add it as a custom connector.
Q: Can the AI delete Zoho records?
A: Only if the server has the tool and your profile allows it. Deleted records go to the recycle bin first. The crm-data-insights server can't delete anything.
Q: Do you need a developer to set it up?
A: No. For Claude it's a matter of copying an address and signing in. An admin should decide which servers are on and who can use them.
```

```cta
Looking for a CRM with one address for your AI app? Try Omniscient free.
```
