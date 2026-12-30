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
Omniscient | tryomniscient.com | An agentic CRM for the whole sales motion | Every plan | One small server, little to set up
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

[Omniscient](/) is an agentic CRM that covers a B2B team's sales work from finding leads to closing deals. Its [MCP server](/product/mcp/) is one address with five tools. You can keep it read only, and none of the tools can delete a record. Emails and meetings from Gmail or Outlook are filed on the right person, so there's less of the clean-up described in week 2.

![Deals to look at this week, listed in Omniscient](/assets/blog/product/otto-deals-this-week.webp "The week 1 question about deals that need attention, asked inside Omniscient")

It also has a Chrome extension that shows past emails and meetings next to a person's LinkedIn profile.

![Past emails and meetings with a person in the Omniscient side panel](/assets/blog/product/extension-activity.webp "A contact's email and meeting history in the side panel")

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

Omniscient doesn't do invoicing, stock or a help desk. The tile company in our example would still need another tool to track its inventory, and Zoho's range of apps is a real advantage there. It's also a newer product with a shorter track record than Zoho. Omniscient suits B2B teams that want lead finding, outreach and deals in one CRM with a simple AI connection.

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
Looking for a CRM with less to set up? See how Omniscient works with your own inbox.
```
