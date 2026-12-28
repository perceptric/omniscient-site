---
title: "Twenty Review (2027): Is It a Good CRM?"
slug: twenty-review
target_keyword: "twenty crm review"
meta_description: "Twenty is an open-source CRM from $9 a user, or free if you host it yourself. What you get, what each plan leaves out, and who should pick something else."
type: review
topic: crm
updated: 2026-12-27
summary: "A review of Twenty for people deciding between the $9 cloud plan, hosting it themselves and a CRM that comes with more decided for them."
---

# Twenty Review (2027): Is It a Good CRM?

Every company has one piece of software that somebody's cousin built. It's ugly, it does exactly what the business needs, and everyone is a little afraid of the day the cousin moves to Portugal.

Twenty is an attempt to give you that fit without the cousin. It's an open-source CRM that looks like a modern app, lets you create your own kinds of records, and lets a developer change nearly everything else. You can rent it for $9 a user, or run it on your own server for free.

**Twenty is a good CRM if your business doesn't fit the usual contacts and deals, and someone on the team enjoys setting things up. It's one of the cheapest ways to get custom records. If you want a CRM that arrives with opinions about how to sell, or one that finds you customers, look elsewhere.**

This review comes from Twenty's own website, documentation and release notes, read in December 2026. We haven't run it ourselves. We also make a CRM, Omniscient, and it's a competitor, so I've kept it to one section near the end.

```tools
Tool | Domain | What it is | Starting price | Best for
Twenty | twenty.com | An open-source CRM you can rent or host yourself | [$9 per user a month, billed yearly](https://twenty.com/pricing) | Teams with unusual data and someone who likes setup
Attio | attio.com | A flexible CRM with no server to run | [$0 for 3 seats](https://attio.com/pricing) | Custom records without running anything yourself
Omniscient | tryomniscient.com | An agentic CRM that runs your whole sales motion, from finding leads to closing deals, on one shared memory | [$39 per seat a month, billed yearly](/pricing/) | B2B teams that need to find buyers too
```

## The short version

```graphic
kind: cols
# Twenty at a glance
col: Good
+ Custom records and fields on the $9 plan
+ Free to host yourself
+ Google, Microsoft and other mailboxes
+ Claude and ChatGPT can read and update it
col: Less good
- No free seats for people who only look
- Custom roles start at $19 on the cloud
- Single sign-on starts at $39 on the cloud
- You design the process yourself
```

## What Twenty does well

![Twenty homepage](tool:twenty.com)

### It lets you describe your own business

Say you run a crane hire company with eight people in the office. Your deals aren't "a contact and an amount". They're a contractor, a building site, a crane, a driver, and a permit from the city that is always late.

In many CRMs you'd cram that into a notes field. In Twenty you create a Site, a Crane and a Permit as proper records, link them to each other, and look at them as a table, a board or a calendar. That's on every plan, with no charge per custom object.

The calendar view is the quiet winner here. Permits have dates. Put them on a calendar and you can see that three of them run out in the same week, in time to do something about it.

### The price is low, and the free version is real

The cloud Pro plan is $9 per user a month billed yearly. For eight people that's $72 a month. It includes email and calendar sync, workflows, dashboards, AI chat and the API.

If you host it yourself, you get the same CRM features for $0, plus custom roles, which cost extra on the cloud. The documentation is clear about the other side of that: you bring your own AI keys, and help comes from the community on Discord, not from Twenty's team.

### Email isn't only for Google people

You can connect Gmail, Outlook, or any mailbox that speaks IMAP. If your company's email still lives with the web host that made your site in 2011, that matters. You can connect several mailboxes per person, and choose for each one how much teammates see: everything, the subject lines, or only that an email was sent.

Emails then show up on the person, the company and the deal. You can reply from there as well.

### It's moving quickly

The release notes list eight versions in October 2026 alone, with things like Microsoft Teams transcripts and linking an email thread to a deal. I find that a good sign, with one caution. Software that changes twice a week will now and then move a button you were fond of.

## Where Twenty falls short

### The $9 plan trusts everybody

On cloud Pro there are two roles, Admin and Member. If you want the yard manager to see sites but not prices, you need custom roles, and those start on Organization at $19. So do rules such as "you can't mark this deal won without an amount".

For our crane company that's the difference between $72 and $152 a month. Still cheap. But if permissions are the reason you're shopping, compare from $19, not from $9.

### Everybody needs a paid seat

The billing page is direct about this: no free seats for viewers. The accountant who opens the CRM twice a month costs the same as the person who lives in it. At $9 you may shrug. At $39 you'll start asking the accountant what she really needs.

### It asks you to know what you want

This is the real price. A blank, flexible CRM needs someone to decide what a stage means, which fields matter and what should happen when a deal is won. Twenty gives you guides for all of it. It won't do the deciding.

Teams often love this for two weeks. They build beautiful objects for cranes, slings and hard hats, and nobody has called the contractor in Leeds.

### Moving in takes some handwork

You can import CSV or Excel files, up to 10,000 records in each, one type of record per file. Custom fields have to exist before you import, because the file won't create them. And if you're leaving another CRM, its views, workflows and permissions have to be rebuilt by hand. Twenty says all this in its own guide, which I appreciate.

## Twenty pricing

![Twenty for eight people on the cloud, billed yearly: Pro $72, Organization $152, Enterprise $312 a month](eight-people.svg "Prices from twenty.com, December 2026")

| | Cloud Pro | Cloud Organization | Cloud Enterprise |
|---|---|---|---|
| Per user, billed yearly | $9 | $19 | $39 |
| Custom records and fields | Unlimited | Unlimited | Unlimited |
| Roles | Admin and Member | Custom | Custom |
| LinkedIn messages | $7 per account a month | 1 account per member | 1 account per member |
| Recorded calls | No free hours | 10 hours per user a month | 20 hours per user a month |
| Single sign-on | No | No | Yes |

There's a 30-day trial without a card.

The cloud plans also come with a small monthly balance of credits, for workflows and AI. One credit is a dollar of work. Ordinary workflow steps are so cheap that one credit covers 10,000 of them, so automations won't hurt you. Big AI jobs can: the docs say a large one can use about a dollar or more in a single run. If you plan to let AI loose on every record, do that sum first.

### Should you host it yourself?

The software is free. The evening when it stops working is not.

You need a server with at least 2GB of memory, Docker, a secure web address, and backups. Then you need someone who does the upgrades. The upgrade guide starts by telling you, in bold, to back up the database first.

So here's my rule. Host it yourself if you already run other things on servers, or if a client or a law says the data must stay with you. If you'd be learning Docker to save $72 a month, pay the $72.

```tree
# Which Twenty should you pick?
Does someone on your team already look after servers?
  Yes: Do you need support or single sign-on?
    No: Twenty | Self-hosted, free
    Yes: Twenty | Self-hosted Organization, $19 a user, up to 50 seats
  No: Should some people see less than others?
    No: Twenty | Cloud Pro, $9 a user
    Yes: Twenty | Cloud Organization, $19 a user
```

## Who should use Twenty, and who shouldn't

**Pick Twenty if** you track things that aren't deals, you want to own your data, or you have a developer who'll build the odd missing piece. It's also a fair choice if you're simply on a tight budget and patient.

**Look at [Attio](/blog/attio-review/)** if you like the idea of shaping your own CRM and would rather not think about servers or credits. It costs more, and custom records start on its Pro plan.

**Look at Omniscient, which is ours,** if the problem isn't where to put the data but where the next customer comes from. You describe the companies you want, it [finds the people](/product/find-leads/) and emails them from your own mailbox, and on the Pro plan it [suggests deal updates](/product/calls-email-intelligence/) with the sentence from the call or email that backs them up. It has [custom records](/product/data-model/) on every plan too. It isn't open source, you can't host it, and at $39 a seat it costs four times as much as Twenty Pro. Our own Pro, with the deal updates, is $139. For a crane company that gets its work from the same thirty contractors, Twenty is the better buy.

## The verdict

Twenty gives you a lot of CRM for $9, and it's honest about what the $9 leaves out. What it can't give you is an answer to "how should we sell?", and no price fixes that.

If I were the crane company, I'd start the 30-day trial and build only two things: sites and permits. If the team is still updating them in week three, stay. If they've gone back to the whiteboard, the problem was never the software.

```faq
Q: Is Twenty CRM really free?
A: Yes, if you host it yourself. The free version has the CRM features of the cloud Pro plan plus custom roles, with community support. The hosted version starts at $9 per user a month billed yearly, after a 30-day trial.
Q: Is Twenty open source?
A: Yes. The code is on GitHub, and you can run it on your own server or use Twenty's cloud.
Q: Does Twenty work with Gmail and Outlook?
A: Yes. It syncs email and calendars from Google and Microsoft accounts, and connects to other mailboxes through IMAP.
Q: Can I use Twenty with Claude or ChatGPT?
A: Yes. Cloud workspaces come with an MCP server, so your assistant can read and update the CRM.
Q: Do I need a developer to use Twenty?
A: Not for custom records, fields, views and simple workflows, which are made in the settings. You'll want one for hosting it yourself or building your own apps.
```

```cta
Would you rather have the next customers found for you? Try Omniscient free for 14 days.
```
