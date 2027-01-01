---
title: "Twenty Review (2027): Is It a Good CRM?"
slug: twenty-review
target_keyword: "twenty crm review"
meta_description: "Twenty is an open-source CRM from $9 a user, or free if you host it yourself. What you get, what each plan leaves out, and who should pick something else."
type: review
topic: crm
updated: 2026-12-30
summary: "A review of Twenty for teams deciding between the $9 cloud plan, hosting it themselves and a CRM that needs less setup."
---

# Twenty Review (2027): Is It a Good CRM?

Twenty offers something few CRMs do: you can shape it around your business, read its code, and run it on your own server for free. If you'd rather not manage a server, the hosted version starts at $9 a user.

That flexibility comes with work, so the main question is whether your team has the time and skills for it. This review covers what Twenty includes, how the cloud and self-hosted versions compare, what each plan costs, and which teams should look at something else.

It's based on Twenty's website, documentation and release notes, read in December 2026.

## What is Twenty?

Twenty is an open-source CRM. Open source means the code is public, so a developer can inspect it, change it and build on it. In daily use, it looks like a modern web app with tables, boards, calendars and record pages.

![Twenty homepage](tool:twenty.com)

You can use it in two ways. Twenty can host it for you in the cloud, or you can install it on your own server. Both versions let you create your own record types without writing code.

## Is Twenty a good CRM?

**Yes, if your business doesn't fit the usual contacts and deals, and someone on your team enjoys setting things up.** It's one of the least expensive ways to get custom records, and the free self-hosted version is a complete CRM.

It's a weaker choice if you want a ready-made sales process, or if you need the CRM to find new customers for you.

## Who is Twenty for?

Twenty is a good fit for:

- **Companies that track more than deals,** such as sites, equipment, permits or properties
- **Teams with a developer,** who can extend it or connect it to other systems
- **Organizations that must keep data on their own servers,** because of a client contract or a regulation
- **Small teams on a tight budget,** as long as someone has time for the setup

## Twenty's main features

Here are Twenty's main features:

- **Open source:** host it yourself for free, or use the cloud version
- **Custom objects, fields, and views:** as many as you want, on every plan
- **Email and calendar sync:** with Google, Microsoft and other mailboxes, from Pro
- **Workflows:** automate steps without code, on every plan
- **AI chat and AI agents:** ask questions, score leads and draft follow-ups, from Pro
- **Dashboards:** unlimited, from Pro
- **API and webhooks:** on every plan
- **MCP:** use it from Claude, ChatGPT, or Cursor, on every Cloud plan
- **Call recording:** 10 free hours per user a month, from Organization
- **Custom roles and validation rules:** from Organization in the cloud
- **SSO:** on Enterprise in the cloud

### Custom records

This is Twenty's biggest strength. Say you run a crane hire company with eight people in the office. Each deal involves a contractor, a building site, a crane and a city permit, and a standard CRM would have you keep most of that in a notes field.

In Twenty, you can create a Site, a Crane and a Permit as separate records and link them together. You can view them as a table, a board or a calendar. There's no charge for each custom object, and it's available on every plan.

The calendar view is especially useful for anything with a deadline. With permits on a calendar, the team can see which ones expire in the same week and renew them in time.

### Email and calendar

You can connect Gmail, Outlook or any mailbox that uses IMAP, a standard that most email providers support. That makes Twenty an option for companies whose email isn't with Google or Microsoft.

Each person can connect several mailboxes. For each one, you choose what teammates can see: the full message, the subject line, or only that an email was sent. Messages appear on the related person, company and deal, and you can reply from there.

### Workflows and AI

Workflows run a set of steps when something happens, such as creating a task when a deal changes stage. You build them in the settings without code.

The AI chat answers questions about your data and understands which record you have open. You can also add AI agents to a workflow to sort new leads, fill in company details or draft a follow-up from meeting notes. Both respect the permissions you've given each role, so the AI can't show someone a record they aren't allowed to see.

On the cloud version, each person gets a weekly allowance for AI chat, at about 100 tasks on Pro and 200 on Organization. Workflows use a separate balance of credits, which the pricing section covers.

### Release pace

Twenty changes quickly. Its release notes list eight versions in October 2026 alone, including saved transcripts from Microsoft Teams and links between emails and deals. New features arrive often, though screens may also move, so anyone writing internal guides should expect to update them.

## How much does Twenty cost?

Cloud plans are priced per user a month, billed yearly. There's a 30-day free trial, and you don't need a card. For the eight-person crane company, the totals look like this:

![Twenty for eight people on the cloud, billed yearly: Pro $72, Organization $152, Enterprise $312 a month](eight-people.svg "Prices from twenty.com, December 2026")

| | Cloud Pro | Cloud Organization | Cloud Enterprise |
|---|---|---|---|
| Per user, billed yearly | $9 | $19 | $39 |
| Custom records and fields | Unlimited | Unlimited | Unlimited |
| Roles | Admin and Member | Custom | Custom |
| LinkedIn messages | $7 per account a month | 1 account per member | 1 account per member |
| Recorded calls | No free hours | 10 hours per user a month | 20 hours per user a month |
| Single sign-on | No | No | Yes |

Twenty's pages differ on LinkedIn for Pro. The documentation lists it at $7 per account, and the comparison table on the pricing page marks it as not included, so confirm this before you rely on it.

### Permissions raise the price

Cloud Pro has two roles, Admin and Member. If the yard manager should see sites but not prices, you need custom roles, which start on Organization at $19 a user. That plan also adds validation rules, such as requiring an amount before a deal can be marked as won.

For the crane company, the change takes the bill from $72 to $152 a month. It's still inexpensive, but if permissions matter to you, treat $19 as the starting price.

### Everyone needs a paid seat

Twenty doesn't offer free seats for people who only view records. An accountant who checks the CRM twice a month costs as much as a full-time user. At $9 that's a small amount, and at $39 it's worth counting carefully.

### Credits for workflows and AI

Each cloud plan includes a monthly balance of credits, with 1 per user on Pro. One credit is worth a dollar of usage and covers about 10,000 ordinary workflow steps, so simple automations cost very little.

Large AI jobs use more. Twenty's documentation says one can cost about a dollar or more in a single run. If you plan to run AI across every record, test it on a small group first and check the usage page.

### Should you host Twenty yourself?

Self-hosting gives you the CRM features of cloud Pro for $0, and it includes custom roles as well. You supply your own AI keys, and support comes from the community on Discord.

The software is free, but running it takes time. You need a server with at least 2GB of memory, Docker, a secure web address and backups. Someone also has to install the upgrades, and Twenty's guide says to back up the database before each one.

Host it yourself if you already manage other servers, or if your data has to stay under your control. If you'd have to learn all of that just for the CRM, the $72 a month for cloud Pro is money well spent.

```tree
# Which version of Twenty should you choose?
Does someone on your team already look after servers?
  Yes: Do you need support or single sign-on?
    No: Twenty | Self-hosted, free
    Yes: Twenty | Self-hosted Organization, $19 a user, up to 50 seats
  No: Should some people see less than others?
    No: Twenty | Cloud Pro, $9 a user
    Yes: Twenty | Cloud Organization, $19 a user
```

## Setting up and importing data

Plan for some preparation before your team can use Twenty. Someone has to decide which records you need, what each stage means, and what should happen when a deal is won. Twenty has guides for each step, but the decisions are yours.

You can import CSV or Excel files with up to 10,000 records each, and one type of record per file. Create your custom fields first, because the import won't add them. If you're moving from another CRM, its views, workflows and permissions have to be rebuilt by hand.

A common risk with flexible tools is building too much at the start. Begin with the two records that matter most, and add others once the team is using those.

## Twenty pros and cons

### Pros

- **Custom records at $9 a user:** Many CRMs keep these for more expensive plans, and Twenty doesn't limit how many you create.
- **A complete free version:** Self-hosting includes the main CRM features and custom roles.
- **Works with most email providers:** IMAP support means you aren't tied to Google or Microsoft.
- **Control over your data:** You can keep customer records on your own servers.
- **Open to AI assistants:** Claude and ChatGPT can read and update a cloud workspace.

### Cons

- **You design the process:** There's no built-in sales method, so a busy team may struggle to get started.
- **Basic permissions on cloud Pro:** Limiting what people can see takes the $19 plan.
- **No free viewers:** Each occasional user adds to the bill.
- **SSO is expensive in the cloud:** It's only on Enterprise, at $39 a user.
- **Self-hosting needs skills:** Upgrades, backups and outages are your responsibility.

## Twenty alternatives

```graphic
kind: cols
# Twenty at a glance
col: Strong points
+ Custom records and fields on the $9 plan
+ Free to host yourself
+ Google, Microsoft and other mailboxes
+ Claude and ChatGPT can read and update it
col: Limits
- No free seats for people who only look
- Custom roles start at $19 on the cloud
- Single sign-on starts at $39 on the cloud
- You design the process yourself
```

If those limits rule it out, these two are worth comparing:

```tools
Tool | Domain | What it is | Starting price | Best for
Twenty | twenty.com | An open-source CRM you can rent or host yourself | [$9 per user a month, billed yearly](https://twenty.com/pricing) | Teams with unusual data and someone who likes setup
Attio | attio.com | A flexible CRM with no server to run | [$0 for 3 seats](https://attio.com/pricing) | Custom records without running anything yourself
Omniscient | tryomniscient.com | An agentic CRM that runs your whole sales motion, from finding leads to closing deals, on one shared memory | [From $19 a month for the whole team](/pricing/) | B2B teams that need to find buyers too
```

### Attio

[Attio](/blog/attio-review/) also lets you design your own CRM, and it creates people and companies from your email and calendar. It's free for up to 3 people. Choose it if you want flexibility in a fully hosted product. It costs more than Twenty, because custom records start on its Pro plan, at $100 a month for the first seat billed yearly.

### Omniscient

[Omniscient](/) is an agentic CRM for teams that also need to find their next customers. You describe the companies you want, and it [finds the people](/product/find-leads/) and emails them from your own mailbox. It has [custom records](/product/data-model/) too. After a call, it [suggests deal updates](/product/calls-email-intelligence/) and shows the sentence from the call or email behind each one.

It isn't open source, and you can't host it yourself. Starter is $19 a month for the whole team and Growth is $69, and the AI agent is $20 for each person who uses it. Eight people who all use it on Growth would pay $229 a month, compared with $72 on Twenty Pro, and 3 of them could connect an inbox. A crane company that gets most of its work from the same thirty contractors has little use for lead finding, so Twenty is the better fit there.

## Final verdict

Twenty offers a great deal for $9 a user, and its website is clear about what that plan leaves out. It's an excellent choice for a team with specific data, some technical confidence and a limited budget.

Choose something else if nobody has time to design the system, or if you expect the CRM to bring a sales process with it. Budget for Organization if you need detailed permissions.

The best way to decide is to use the 30-day trial on something small. The crane company could build only sites and permits, then check in the third week whether the team is still updating them. If they are, it's safe to build the rest.

```faq
Q: Is Twenty CRM really free?
A: Yes, if you host it yourself. The free version has the CRM features of the cloud Pro plan plus custom roles, with community support. The hosted version starts at $9 per user a month billed yearly, after a 30-day trial.
Q: Is Twenty open source?
A: Yes. The code is on GitHub, and you can run it on your own server or use Twenty's cloud.
Q: Does Twenty work with Gmail and Outlook?
A: Yes. It syncs email and calendars from Google and Microsoft accounts, and connects to other mailboxes through IMAP.
Q: Does Twenty work with Claude or ChatGPT?
A: Yes. Cloud workspaces come with an MCP server, so your assistant can read and update the CRM.
Q: Do you need a developer to use Twenty?
A: Not for custom records, fields, views and simple workflows, which are made in the settings. You'll want one for hosting it yourself or building your own apps.
```

```cta
Find your next customers and manage every deal in one CRM. Start free in Omniscient with the CRM and 25 contacts.
```
