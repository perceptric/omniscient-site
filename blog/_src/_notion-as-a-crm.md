---
title: "How to Use Notion as a CRM (2027)"
slug: notion-as-a-crm
target_keyword: "notion crm"
meta_description: "Build a Notion CRM in an afternoon: three linked tables, a deal board, a follow-up list and one formula that shows who you've forgotten. Plus when to stop."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Three linked tables, four views and one formula: a Notion CRM you'll still be using in March, and the signs you've outgrown it."
---

# How to Use Notion as a CRM (2027)

There are more than 2,500 CRM templates in Notion's gallery. You could spend a pleasant evening trying them out, pick one with a nice cover image, and be back to a list on the back of an envelope by the end of the month.

I don't think the templates are bad. They're somebody else's CRM, that's all, with a field for "NPS score" and a dashboard about revenue by continent. You have eleven clients and one of them is waiting for a quote.

A Notion CRM works when it's small enough that you'll really fill it in. This guide builds one like that from scratch. It takes an afternoon, and you'll understand every part of it, which matters when something looks off later.

**To use Notion as a CRM, make three databases: Companies, People and Deals. Link them with relation properties, give Deals a Status property, and add a board view grouped by it. Then make one filtered view of deals whose next step is due. That view is the CRM. Everything else is storage.**

## Is Notion a Good CRM for You?

Notion isn't a CRM. It's a box of very good parts, and you can build one with them. Whether you should depends on what your week looks like.

| Notion fits when | Look elsewhere when |
|---|---|
| One to three people talk to customers | Five people do, and they all need the history |
| You have dozens of open conversations | You have hundreds |
| Your client work already lives in Notion | Your work lives in email and calls |
| You don't mind typing the notes | Nobody on the team types notes, ever |

That last row decides more than the others. In Notion, you're the one who writes things down. If that isn't happening in your current tool, it won't start because the new one is prettier.

## What You'll Build

Our example is a studio of two, Anna and Teo, who film product videos for furniture brands. They have around forty companies in their orbit, nine open projects to win, and all of it in Anna's inbox.

```graphic
kind: cards
# Three tables, linked to each other
doc | Companies | What they make, website and owner. Shows the total value of its deals. | [= Has people and deals]
person | People | Email, phone, role and the last time you spoke. | [= Belongs to a company]
money | Deals | Status, value, next step and its date. | [+ This one pays you]
```

Why three tables and not one? Because the chair company has two contacts and has bought three videos. In a single table you'd type its name five times and fix its address in one of them.

## Step 1: Make the Three Tables

Create a new page, choose a table, and call it **Companies**. Do the same for **People** and **Deals**. If you have a list in Excel or Google Sheets, save it as a CSV and bring it in through **Settings > Import**, or type `/csv` on a page.

Then give each table only these properties:

| Table | Property | Type |
|---|---|---|
| Companies | What they make, Website, Owner | Text, URL, Person |
| People | Email, Phone, Role, Last contact | Email, Phone, Text, Date |
| Deals | Status, Value, Next step, Next step date, Owner | Status, Number, Text, Date, Person |

I know. You want to add industry, lead source, size, priority and mood. Leave them out for two weeks. If you haven't missed a field by then, you've saved yourself from filling it in forty times.

## Step 2: Link Them

In **People**, add a property of the type **Relation**, choose the Companies table, and switch on the option to show it on Companies too. Set the limit to one page, since a person usually works at one company. Then do the same from **Deals** to Companies.

Now open the chair company. You'll see its people and its deals right there, without having typed either.

One more, because it's useful and it feels like magic: in Companies, add a **Rollup**. Point it at the Deals relation, choose Value, and set it to **Sum**. Every company now shows what it's worth to you.

## Step 3: Set Your Deal Stages

Open the Status property in Deals and name the steps after things that happen. For the studio:

1. **Talking.** They've answered, and there's a real project.
2. **Quote sent.** They have a number.
3. **Yes, waiting for paperwork.** Verbal yes, nothing signed.
4. **Won.**
5. **Lost.** With a one-line reason in the page.

Notice there's no "Interested" stage. Everybody's interested. A stage should mean something you could show a skeptical friend.

Then click **+** next to the view name, add a **Board**, and group it by Status. That's your pipeline, and you can drag cards across it.

## Step 4: Build the Four Views You'll Use

Each view is a filter on the same tables, so nothing gets copied.

```graphic
kind: rows
# Four views and what each one is for
Follow up | [+ Open daily] | Deals where the next step date is today or earlier, and the status isn't Won or Lost
Pipeline | [= Weekly] | The board, grouped by status
No next step | [~ Weekly] | Open deals where the next step date is empty. Should have zero rows
Gone quiet | [= Monthly] | People, sorted by the longest time since the last contact
```

"Follow up" is the one that earns money. Put it on the page you open first in the morning, above everything else.

"No next step" is a small trap for your own optimism. A deal with no next step is a deal that's waiting for the client to remember you. Anna found three in there on the first day, and one of them was the biggest.

## Step 5: Add the "Forgotten People" Formula

In **People**, add a **Formula** property called "Days quiet" and paste this:

`dateBetween(now(), prop("Last contact"), "days")`

It counts the days since the date in Last contact. Sort the table by it, largest first, and the top of the list is everyone you meant to write to.

It only works if you change the date when you talk to somebody. Which brings us to the honest part.

## Step 6: Make It a Habit

A Notion CRM dies from neglect, never from missing features. Two small habits keep it alive:

- **After each call, before anything else:** update the next step and its date. Two fields. Thirty seconds.
- **On Friday, ten minutes together:** open "No next step" until it's empty, then look at the board.

You can take some typing away. Notion's **database automations** can set a date when a status changes, or tell Teo in Notion when a deal moves to Won. Click the lightning icon at the top of the table, choose a trigger and an action. They need a paid Notion plan. And if new clients come through your website, a Notion **form** can drop them straight into the table. Forms work on every plan.

Notion also has AI agents that can read a connected Gmail or Outlook inbox and act on new emails. It's worth a try if your plan includes them. Note one thing from Notion's own help page first: anybody you share such an agent with can see the emails in that inbox.

## What a Notion CRM Can't Do for You

Fair warning about the parts that start to pinch, usually around the third person or the hundredth contact:

- **It doesn't know what happened.** An email from the chair company doesn't change "Last contact". You do.
- **It can't tell you what was said.** The reason they postponed is in Anna's inbox, or in her head.
- **Two people can have two versions.** Teo calls a client that Anna wrote to that morning, because the page didn't say so.
- **It won't find you new customers.** A database only has who you put in.

None of that matters with nine deals. With ninety, it's a part-time job.

## When to Move On, and Where To

You've outgrown it when two of these are true: you keep finding emails that never made it into Notion, a client got contacted twice in a day, or the Friday ten minutes have become an hour.

Then you want a CRM that fills itself in from your inbox and calls. We make one. [Omniscient](/) syncs Gmail or Outlook and your calendar, [writes notes from Zoom, Google Meet and Teams calls](/product/meetings/), and suggests the next step for you to accept. You can bring your list over as a CSV and recreate the fields you like as [custom fields](/product/data-model/).

![A pipeline board in Omniscient](/assets/blog/product/pipeline-board.webp "The same board, filled in from emails and calls")

What you'd give up is Notion's freedom. Omniscient won't hold your shot lists, your invoices folder and your holiday plan on the same page. Plenty of teams keep Notion for the work and use a CRM for the selling, and that's a sensible split.

If you'd like to see more options, the [best CRMs for founders](/blog/best-crm-for-founders/) covers tools for very small teams.

## Conclusion

Three tables, two links, one board, one follow-up list. Build that this afternoon and resist everything else.

Then use the follow-up view for two weeks. If you open it every morning, you've got a CRM. If you don't, a fancier template wouldn't have saved it.

```faq
Q: Is there a free Notion CRM template?
A: Yes, lots. Notion's template gallery has a CRM category with free and paid ones, made by Notion and by independent creators. Take one with few fields, or delete most of the fields after you copy it.
Q: Can Notion sync my emails like a CRM?
A: Not as part of a normal database. Its AI agents can connect to Gmail or Outlook on plans that include them, and other companies sell sync tools. A CRM with email sync does this out of the box.
Q: How many contacts can a Notion CRM handle?
A: Technically thousands. In practice the limit is you, because someone has to keep the details current by hand.
Q: Should I use one database or three?
A: Three, linked together, as soon as a company has more than one contact or more than one deal. If you only ever deal with single people, one table is enough.
Q: Can I send emails from Notion?
A: A database automation can send an email from your Gmail account when something changes. It's fine for a simple notice. For follow-ups that stop when someone replies, use a sales tool.
```

```cta
Outgrown the table? See your deals fill in from your emails and calls. Try Omniscient free.
```
