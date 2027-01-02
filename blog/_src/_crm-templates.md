---
title: "CRM Templates: 3 Free Sheets and When to Switch (2027)"
slug: crm-templates
target_keyword: "crm template"
meta_description: "Download a free CRM template for Google Sheets or Excel: people, deals and a log of what was said. Add two formulas and learn the four signs you've outgrown it."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Three free CRM sheets for Google Sheets or Excel, two formulas that make them useful, and four signs that it's time for a real CRM."
---

# CRM Templates: 3 Free Sheets and When to Switch (2027)

A spreadsheet is a sensible place to start when you have a small team and a manageable number of customers. It can cost nothing, your team probably knows how to use one already, and you can set it up this afternoon.

The template on this page is small on purpose. Extra columns take time to fill in and are often left empty, so we've kept only the ones that help you follow up. You'll also get two formulas, one for what's due today and one for the value of your open deals, and a simple way to tell when you need something more.

**This free CRM template has three sheets: people, deals and a log of what was said. They're plain CSV files, so they open in Google Sheets, Excel and Numbers. There's nothing to sign up for.**

- [Download the People sheet](/assets/blog/crm-templates/crm-template-people.csv)
- [Download the Deals sheet](/assets/blog/crm-templates/crm-template-deals.csv)
- [Download the Log sheet](/assets/blog/crm-templates/crm-template-log.csv)

Each file has a few sample rows, so you can see how it's meant to be filled in. Delete them when you're ready to add your own.

## Sheet 1: People

The sample rows come from a shop that makes signs. Three people work there: Ray and Ines sell and install, and Oskar runs the workshop. They have around 90 customers, and most of the contact details are still in Ray's phone.

| Name | Company | Job | Email | Phone | How we met | Owner | Notes |
|---|---|---|---|---|---|---|---|
| Dolores Finch | Corner Cafe | Owner | dolores@... | 555-0141 | Walked in | Ray | Prefers a call before 8 AM |
| Hasan Demir | Eastgate Clinic | Office manager | hasan@... | 555-0172 | Website form | Ines | Needs approval from two partners |
| Beth Lowry | Hill Street School | Business manager | beth@... | 555-0118 | Referral from Hasan | Ines | Budget year starts in July |

Two columns deserve special attention:

- **How we met** shows where your customers come from. After a year, you can sort by it and see whether referrals, your website or walk-ins bring in the most business.
- **Owner** names the one person responsible for each customer. Without it, two colleagues can each assume the other one is following up.

## Sheet 2: Deals

| Deal | Company | Value | Stage | Next step | Next step date | Owner |
|---|---|---|---|---|---|---|
| Sign above the door | Corner Cafe | $1,850 | Quoted | Call about the green | Jan 6 | Ray |
| Lobby letters | Eastgate Clinic | $4,200 | Site visit | Measure the wall | Jan 8 | Ines |
| Signs for three buildings | Hill Street School | $11,400 | Quoted | Send samples of the panels | Jan 12 | Ines |
| Window film | Loop Gym | $960 | Won | Install | Jan 14 | Ray |
| Lightbox | Spoke Bikes | $2,300 | Lost | | | Ray |

The download has two more columns: the contact person, and the reason a deal was lost.

Keep to five stages at most. The sign shop uses New, Site visit, Quoted, Won and Lost. If you feel you need a stage such as "Quoted, waiting for an answer", write that in the next step instead. Your stages stay easy to count, and the detail is still there.

The two next-step columns matter most in this sheet. A date tells you when to act, so give every open deal one, even if it's only "call to check in".

## Sheet 3: Log

| Date | Company | Who | How | What was said | What we promised |
|---|---|---|---|---|---|
| Dec 18 | Corner Cafe | Ray | Call | Likes the quote but wants a darker green | A color sample by Jan 6 |
| Dec 19 | Hill Street School | Ines | Email | The board meets on January 20 | Panel samples before the meeting |

Add one row for each conversation that changes something: a decision, a date, a concern or a promise. You can leave out short thank-you emails.

The log pays off when someone else has to step in. If Dolores calls while Ray is installing a sign, Ines can read two rows and give her a useful answer. It also takes the most effort to maintain, so it's usually the first sheet to fall behind. We'll come back to that below.

## How to set it up in Google Sheets

```steps
1. Open a new sheet: Go to Google Sheets and start a blank one.
2. Bring in the first file: Click File, then Import, and upload the People file. Choose "Replace current sheet".
3. Add the other two: Import again for Deals and Log, and choose "Insert new sheets" this time.
4. Name the tabs: Call them People, Deals and Log. The formulas below use the name Deals.
5. Make Stage a dropdown: Select the cells in the Stage column, click Insert, then Dropdown, and type your five stages.
```

The dropdown keeps spelling consistent. Without it, "Quoted" and "quote sent" become two separate stages, and your totals stop being reliable. In Excel, open each file and move the sheets into one workbook.

### Two formulas worth adding

Make a fourth tab called Today, and paste this into the first cell. It lists every open deal whose next step is due or late:

```
=FILTER(Deals!A2:H,
  Deals!G2:G<>"",
  Deals!G2:G<=TODAY(),
  Deals!E2:E<>"Won",
  Deals!E2:E<>"Lost")
```

If nothing is due, Google Sheets shows an error message because the list is empty. That's expected, and it goes away when the next date arrives.

A few columns to the right, add the total value of your open deals:

```
=SUMIFS(Deals!D2:D,
  Deals!E2:E,"<>Won",
  Deals!E2:E,"<>Lost")
```

For the sign shop, that's $17,450: the cafe, the clinic and the school together. Both formulas are written for Google Sheets. In Excel, use full ranges, such as A2:H500, in place of A2:H.

Try to open the Today tab at the start of each working day. It takes a minute, and it's the habit that keeps follow-ups from being missed.

## Four signs you've outgrown the template

A sheet can serve you well for a long time. These signs tell you when it's costing more than it saves:

```graphic
kind: rows
# Stay or switch?
> Two or more of these in one month, and it's time
You both called the same customer this week | [- Switch] | Neither of you had written it down yet
The log stops in the middle of last month | [- Switch] | Nobody has time to type up emails
Someone sorted one column and not the rest | [- Switch] | Customers now have the wrong phone numbers
You have to ask Ray, because it's in his inbox | [- Switch] | The sheet shows the deal without the conversation
You're the only one using it, and it's up to date | [+ Stay] | The free sheet still does the job
```

The first four share a cause. A sheet only holds what someone types into it, and data entry is often the first task people skip in a busy week.

You can estimate what that typing costs you. Say Ray and Ines each spend 20 minutes a day copying emails and calls into the log. Over 21 working days, that's 14 hours a month between them. At that level, a CRM that logs email automatically is likely to be worth paying for. If it's closer to one hour a month, the sheet is still the better deal.

## Moving to a real CRM

A tidy sheet makes the move much easier, because many CRMs can import CSV files. Set aside an afternoon and work through these steps:

1. **Remove old contacts.** Delete anyone you no longer expect to do business with, so you don't pay to store them or email them by accident.
2. **Check the contact details.** Each row needs an email address or a phone number.
3. **Import People first, then Deals.** Deals need an existing customer to connect to.
4. **Connect your email.** New conversations can then be saved without typing.
5. **Keep the sheet for a month as a backup.** Stop editing it, so there's only one current version.

![A CSV file ready to import into Omniscient, with each column matched to a field](/assets/blog/product/import-csv.webp "Importing a CSV file into Omniscient, with each column matched to a field")

A free plan is a reasonable next step for a small team. Attio's covers up to 3 users, which would fit the sign shop. HubSpot's covers up to 2.

**[Omniscient](/)** is an agentic CRM for B2B teams. It holds the same three things as your sheets, and it fills in much of the log for you. Here's what happens to each sheet when the sign shop moves:

- **People** becomes the People and Companies pages. You import the CSV in the steps above, and Omniscient shows which field each column goes to before it starts.
- **Deals** becomes a board. You rename the stages to New, Site visit, Quoted, Won and Lost, and "Sign above the door" shows up as a card under Quoted with $1,850 and Ray's name on it.
- **Log** becomes the timeline on each record. Once a mailbox and its calendar are connected, new emails and meetings are added to the right customer every few minutes.

![A pipeline board in Omniscient with deals in columns by stage, each with its company, value, close date and owner](/assets/blog/product/pipeline-board.webp "The same information as the Deals sheet, shown as a pipeline board")

You can also set a rule for quotes. A workflow starts when a deal moves to Quoted, waits three days and checks for a reply. If the cafe hasn't answered, it sends the reminder you wrote in the same email thread. If they have, it tells Ray.

![A workflow in Omniscient that starts when a deal reaches the Proposal stage, waits 3 days, checks for a reply and then notifies the owner or sends an email](/assets/blog/product/workflow.webp "The next-step date from your sheet, turned into a rule")

The free plan covers the CRM and 25 new contacts with verified emails. Connecting one mailbox and sending follow-ups is part of Starter, at $19 a month for the whole team. To connect both Ray's and Ines's, you'd need Growth, at $69 with up to three. That's worthwhile if you want to find customers and manage deals in one place, and more than you need if a shared contact list is enough.

To compare more options, see [our guide to CRMs for founders](/blog/best-crm-for-founders/), which covers small teams. If data entry is your main problem, start with [CRMs with automatic data entry](/blog/crm-with-automatic-data-entry/).

## Conclusion

A simple template is enough if it tells you who to contact, what you promised and when to follow up. These three sheets do that for one or two people selling to a few hundred contacts.

To get started, download the files, enter the ten deals you're working on now and add the first formula. Look at the log again in a month or two. If it's up to date, keep going with the sheet. If it isn't, a CRM that records conversations for you is a good next step. We hope the template saves you some time.

```faq
Q: Is there a free CRM template for Google Sheets?
A: Yes. The three files on this page are free and need no sign-up. Import them into one Google Sheet as People, Deals and Log, then add the two formulas to see what's due today.
Q: Can you use Excel as a CRM?
A: Yes, for one or two people and up to a few hundred contacts. Keep people, deals and conversations on separate sheets, and give each deal a next step with a date.
Q: What should a CRM template include?
A: Names and contact details, who owns the customer, the deals with their value and stage, a next step with a date, and a short log of what was said. Keep the number of columns small, so people have time to fill them in.
Q: When should you switch from a spreadsheet to a CRM?
A: When two people contact the same customer by accident, when nobody fills in the log anymore, or when important details are stuck in someone's inbox.
Q: How do you move a CRM spreadsheet into a real CRM?
A: Clean it up, save each sheet as a CSV file and use the CRM's import. Bring in people first and deals second, then connect your email so new conversations are saved automatically.
```

```cta
Upload your sheet and see your customers and deals in a real CRM.
```
