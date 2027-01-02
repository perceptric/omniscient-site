---
title: "How to Use Notion as a CRM (2027)"
slug: notion-as-a-crm
target_keyword: "notion crm"
meta_description: "Build a Notion CRM in an afternoon: three linked tables, a deal board, a follow-up list and one formula that shows who's gone quiet. Plus when to move on."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Three linked tables, four views and one formula: how to build a simple Notion CRM, keep it current and tell when you've outgrown it."
---

# How to Use Notion as a CRM (2027)

If your team already works in Notion, you can build a simple CRM there in an afternoon. It can hold your companies, contacts and deals, and show you each morning who needs a follow-up.

This guide builds one from scratch, step by step. You could also start from one of the more than 2,400 CRM templates in Notion's gallery, but many include fields a small team won't use. Building your own keeps it small, and you'll understand every part if something needs fixing later.

**To use Notion as a CRM, make three databases: Companies, People and Deals. Link them with relation properties, give Deals a Status property, and add a board view grouped by it. Then make one filtered view of deals whose next step is due, and check it every day.**

## Is Notion a good CRM for you?

Notion is a workspace for documents and databases, so it doesn't come with sales features ready to use. You put them together yourself. That suits some teams very well and others less so:

| Notion fits when | Look elsewhere when |
|---|---|
| One to three people talk to customers | Five people do, and they all need the history |
| You have dozens of open conversations | You have hundreds |
| Your client work already lives in Notion | Your work happens mostly in email and calls |
| You don't mind typing the notes | Nobody on the team has time to type notes |

The last row matters most. Everything in a Notion CRM is entered by hand unless you automate it. If your team struggles to update its current tool, Notion won't solve that by itself.

### What it costs

You can build the tables, views and formula below on Notion's free plan. It has a limit on how much content you can add before you have to upgrade, so check it if you're moving a long list. Database automations, which come up in step 6, need a paid plan. Plus is $10 per member a month billed yearly, or $12 billed monthly. For a team of two, that's $20 a month on the yearly plan.

## What you'll build

Say you run a two-person studio that films product videos for furniture brands. You know around forty companies, and you have nine open projects you'd like to win. Most of the details are in one person's inbox.

You'll need three linked tables:

```graphic
kind: cards
# Three tables, linked to each other
doc | Companies | What they make, website and owner. Shows the total value of its deals. | [= Has people and deals]
person | People | Email, phone, role and the last time you spoke. | [= Belongs to a company]
money | Deals | Status, value, next step and its date. | [+ Your pipeline]
```

Separate tables save you from entering the same details again. If a chair company has two contacts and has bought three videos, a single table would list its name five times, and a change of address would have to be made five times too.

## Step 1: Make the three tables

Create a new page, choose a table, and call it **Companies**. Do the same for **People** and **Deals**. If you have a list in Excel or Google Sheets, save it as a CSV and bring it in through **Settings > Import**, or type `/csv` on a page.

Then give each table only these properties:

| Table | Property | Type |
|---|---|---|
| Companies | What they make, Website, Owner | Text, URL, Person |
| People | Email, Phone, Role, Last contact | Email, Phone, Text, Date |
| Deals | Status, Value, Next step, Next step date, Owner | Status, Number, Text, Date, Person |

You may want to add fields such as industry, lead source or priority. Try waiting two weeks first. Each extra field has to be filled in for all forty companies, so it's best to add only the ones you've actually missed.

## Step 2: Link the tables

In **People**, add a property of the type **Relation**, choose the Companies table, and switch on the option to show it on Companies too. Set the limit to one page, since a person usually works at one company. Then do the same from **Deals** to Companies.

When you open a company now, you'll see its people and deals on the same page.

One more property is worth adding here. In Companies, add a **Rollup**, point it at the Deals relation, choose Value, and set it to **Sum**. Each company then shows the total value of its deals, which helps you decide where to spend your time.

## Step 3: Set your deal stages

Open the Status property in Deals and name each step after something that has happened. For the video studio, these would work:

1. **Talking.** They've answered, and there's a real project.
2. **Quote sent.** They have a price from you.
3. **Verbal yes.** They've agreed, and the paperwork isn't signed yet.
4. **Won.**
5. **Lost.** Add a one-line reason on the page.

Stages based on events are easier to keep accurate. A stage called "Interested" depends on someone's opinion, while "Quote sent" is either true or it isn't.

Next, click **+** beside the view name, add a **Board**, and group it by Status. You now have a pipeline, and you can drag deals from one stage to the next.

## Step 4: Build four views

Each view is a filter on the same tables, so nothing gets copied and you only update a deal once.

```graphic
kind: rows
# Four views and what each one is for
Follow up | [+ Open daily] | Deals where the next step date is today or earlier, and the status isn't Won or Lost
Pipeline | [= Weekly] | The board, grouped by status
No next step | [~ Weekly] | Open deals where the next step date is empty. Aim for zero rows
Gone quiet | [= Monthly] | People, sorted by the longest time since the last contact
```

"Follow up" is the view you'll use the most. Place it at the top of the page you open first in the morning.

"No next step" catches deals that would otherwise slip away. If there's no planned action, the deal depends on the client remembering to contact you. When you first open this view, give every deal in it a next step and a date.

## Step 5: Add a formula for people you haven't contacted

In **People**, add a **Formula** property called "Days quiet" and paste this:

`dateBetween(now(), prop("Last contact"), "days")`

It counts the days since the date in Last contact. Sort the table by this property, largest first, and the people you've gone longest without contacting appear at the top.

The formula is only as accurate as the date it reads, so you'll need to update Last contact each time you speak to someone. The next step can make that easier.

## Step 6: Keep it up to date

A Notion CRM is useful as long as people trust what's in it. These two habits will keep it current:

- **After each call:** update the next step and its date before you do anything else. It takes about thirty seconds while the details are fresh.
- **Every Friday:** spend ten minutes together clearing "No next step", then look over the board.

Notion can also take over some of the typing:

- **Database automations** can set a date when a status changes, or notify a teammate when a deal moves to Won. Click the lightning icon at the top of the table, then choose a trigger and an action. You'll need a paid plan.
- **Forms** can add new inquiries from your website straight to a table. They're available on every plan.
- **Custom Agents** can connect to a Gmail or Outlook inbox and act on new emails, on plans that include them. Before you share one, note that Notion's help page says anyone with access to the agent can view emails in the connected inbox.

## Pros and cons of using Notion as a CRM

**Pros**

- **Low cost:** You can start on the free plan. Plus adds automations and lifts the content limit, at $10 per member a month billed yearly.
- **Flexible structure:** You choose every field, stage and view, and you can change them at any time.
- **Work and sales together:** Project notes and briefs can sit in the same workspace as the deal they belong to.

**Cons**

- **Manual updates:** An email from a client doesn't change "Last contact" by itself. Someone has to enter it, or you need an agent set up to help.
- **No record of conversations:** The reason a client postponed stays in your inbox unless somebody copies it over.
- **Risk of double contact:** If a teammate forgets to log an email, you may call the same client that day without knowing.
- **No lead finding:** The database only holds people you've added, so you'll need another source for new customers.

With nine open deals, these limits are easy to manage. At ninety, keeping everything current can take a large part of someone's week.

## When to move to a dedicated CRM

It's time to consider a change if you notice two or more of these:

- You keep finding client emails that were never logged in Notion.
- A client is contacted twice in one day by different people.
- The ten-minute Friday review takes an hour.

[Omniscient](/) is one option at that point. It's an agentic CRM, which means it stores your companies, people and deals as Notion does, and it also has an AI agent, Otto, that does part of the upkeep.

### How the same setup works in Omniscient

**Your three tables are already there.** Companies, People and Opportunities (deals) are linked from the start. To bring your Notion tables over, export each one as a CSV and add it under Imports. Before anything is saved, you see which field each column will go to, and Undo import removes it all if the result isn't right. A file can hold up to 5,000 rows, so forty furniture brands fit easily.

![An import plan in Omniscient for contacts.csv, with the full name, email, job title and company columns each matched to a field](/assets/blog/product/import-csv.webp "Each Notion column is matched to a field before the import starts")

If you added properties such as "Video type" or "Shoot date", you recreate them as [custom fields](/product/data-model/) first. You also set the deal stages by hand. For a video studio, Lead, Brief received, Quote sent and Won would be enough, each with its own win chance.

**The "Last contact" date fills itself in.** You connect Gmail or Outlook and your calendar, and choose how far back to read, up to a year. When a chair company emails to postpone a shoot, the email is saved on the person, the company and the open deal, and Last touch changes to that day. Your colleague can open the company and read why it was postponed.

![The activity on a deal in Omniscient, with an upcoming meeting, an email from the customer and Otto's notes from a call](/assets/blog/product/deal-timeline.webp "The emails and calls on one deal, which in Notion you'd have to copy over")

**Next steps come as suggestions.** With the AI add-on, Otto [writes up your Zoom, Google Meet and Teams calls](/product/meetings/). If the client says "send us two dates in May", it suggests "Send two dates in May" as the deal's next step, with that sentence beside it. You press the check mark to save it or the X to skip it.

**The board and the follow-up view are ready to use.** Deals open as a board, and the same data can be a table, calendar or list. Save a view sorted by Last touch, and you have the "people you haven't contacted" list without writing a formula.

![Omniscient's pipeline board with Lead, Discovery, Demo and Proposal columns, a total for each, and the amount, date and owner on every card](/assets/blog/product/pipeline-board.webp "The deal board, with the value of each stage at the top")

The CRM with custom fields and boards is free. So is a lead list that finds up to 25 people who fit your ideal customer, such as marketing managers at furniture brands. Email sync needs [Starter, at $19 a month](/pricing/) for the whole team, and it connects 1 inbox. If both people at the studio email clients, you'd need Growth at $69, which connects 3. The AI add-on is another $20 a month for whoever uses Otto. For two people on yearly billing, Notion's Plus plan costs $20 a month, so the move makes sense once typing and missed follow-ups cost you more than the difference.

Omniscient won't replace Notion for briefs, scripts and project pages. Many teams keep both: Notion for the work, and a CRM for sales. You can connect the two, so that Otto can look up a Notion page when you ask, though the pages don't sync in the background.

If you'd like to compare other tools for very small teams, see our guide to the [best CRMs for founders](/blog/best-crm-for-founders/).

## Conclusion

Notion can be a good first CRM for a team of up to three people. Set up the three tables, link them, and add the board and the follow-up view this week.

Then use it for two weeks before you add anything. If you open the follow-up view every day, you have a system that works for you. If you don't, a CRM that logs your activity automatically may suit you better. Either way, you'll have your customers in one organized list, which is a great place to start.

```faq
Q: Is there a free Notion CRM template?
A: Yes, there are many. Notion's template gallery has a CRM category with free and paid ones, made by Notion and by outside creators. Choose one with few fields, or delete the ones you don't need after you copy it.
Q: Can Notion sync your emails like a CRM?
A: Not as part of a normal database. Its AI agents can connect to Gmail or Outlook on plans that include them, and other companies sell sync tools. A CRM with email sync does this without extra setup.
Q: How many contacts can a Notion CRM handle?
A: Notion can store thousands of entries. The practical limit is your time, because someone has to keep the details current by hand.
Q: Should you use one database or three?
A: Use three linked databases as soon as a company has more than one contact or more than one deal. If you only deal with individuals, one table is enough.
Q: Can you send emails from Notion?
A: A database automation on a paid plan can send an email from your Gmail account when something changes. That's fine for a simple notice. For follow-ups that stop when someone replies, use a sales tool.
```

```cta
Import your Notion tables and let your emails and meetings land on the right deal. Try Omniscient free.
```
