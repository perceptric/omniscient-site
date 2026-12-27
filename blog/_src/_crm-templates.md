---
title: "CRM Templates: 3 Free Sheets and When to Switch (2027)"
slug: crm-templates
target_keyword: "crm template"
meta_description: "Download a free CRM template for Google Sheets or Excel: people, deals and a log of what was said. Add two formulas and learn the four signs you've outgrown it."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Three free CRM sheets for Google Sheets or Excel, two formulas that make them useful, and four signs that it's time for a real CRM."
---

# CRM Templates: 3 Free Sheets and When to Switch (2027)

You've probably met the free CRM template with 34 columns. There's one for the customer's fax number. There's one called "Lead Temperature" and one called "Sentiment". You download it, admire it, fill in two rows and go back to the notebook.

A template is only good if you still open it in March. So these are small.

**This free CRM template has three sheets: people, deals and a log of what was said. They're plain CSV files, so they open in Google Sheets, Excel and Numbers. There's nothing to sign up for.**

- [Download the People sheet](/assets/blog/crm-templates/crm-template-people.csv)
- [Download the Deals sheet](/assets/blog/crm-templates/crm-template-deals.csv)
- [Download the Log sheet](/assets/blog/crm-templates/crm-template-log.csv)

Each has a few rows filled in, so you can see how it's meant to look. Delete them when you're ready.

## Sheet 1: People

Our example is a shop that makes signs. Three people: Ray and Ines sell and install, and Oskar runs the workshop. They have around 90 customers, and at the moment most of them live in Ray's phone.

| Name | Company | Job | Email | Phone | How we met | Owner | Notes |
|---|---|---|---|---|---|---|---|
| Dolores Finch | Corner Cafe | Owner | dolores@... | 555-0141 | Walked in | Ray | Prefers a call before 8 AM |
| Hasan Demir | Eastgate Clinic | Office manager | hasan@... | 555-0172 | Website form | Ines | Needs approval from two partners |
| Beth Lowry | Hill Street School | Business manager | beth@... | 555-0118 | Referral from Hasan | Ines | Budget year starts in July |

"How we met" looks like a small thing. After a year it tells you where your customers come from, and that's worth more than most reports.

"Owner" is the other one to keep. If two people look after a customer, nobody does.

## Sheet 2: Deals

| Deal | Company | Value | Stage | Next step | Next step date | Owner |
|---|---|---|---|---|---|---|
| Sign above the door | Corner Cafe | $1,850 | Quoted | Call about the green | Jan 6 | Ray |
| Lobby letters | Eastgate Clinic | $4,200 | Site visit | Measure the wall | Jan 8 | Ines |
| Signs for three buildings | Hill Street School | $11,400 | Quoted | Send samples of the panels | Jan 12 | Ines |
| Window film | Loop Gym | $960 | Won | Install | Jan 14 | Ray |
| Lightbox | Spoke Bikes | $2,300 | Lost | | | Ray |

The download has two more columns, for the contact and for why you lost it.

Use five stages at most. The sign shop has New, Site visit, Quoted, Won and Lost. If you're tempted by "Quoted, thinking" and "Quoted, really thinking", that's what the next step is for.

The two next-step columns do all the work here. A deal without a date is a wish.

## Sheet 3: Log

| Date | Company | Who | How | What was said | What we promised |
|---|---|---|---|---|---|
| Dec 18 | Corner Cafe | Ray | Call | Likes the quote but wants a darker green | A color sample by Jan 6 |
| Dec 19 | Hill Street School | Ines | Email | The board meets on January 20 | Panel samples before the meeting |

One row per conversation that mattered. Skip the "thanks!" emails. When Ray is up a ladder and Dolores calls, Ines can look this up and sound as if she'd been there.

It's also the first sheet people stop filling in. More about that below.

## How to set it up in Google Sheets

```steps
1. Open a new sheet: Go to Google Sheets and start a blank one.
2. Bring in the first file: Click File, then Import, and upload the People file. Choose "Replace current sheet".
3. Add the other two: Import again for Deals and Log, and choose "Insert new sheets" this time.
4. Name the tabs: Call them People, Deals and Log. The formulas below use the name Deals.
5. Make Stage a dropdown: Select the cells in the Stage column, click Insert, then Dropdown, and type your five stages.
```

The dropdown stops "Quoted", "quoted" and "Qouted" from becoming three stages. In Excel, open each file and move the sheets into one workbook.

### Two formulas worth adding

Make a fourth tab called Today. In the first cell, paste this. It lists every open deal whose next step is due or late:

```
=FILTER(Deals!A2:H,
  Deals!G2:G<>"",
  Deals!G2:G<=TODAY(),
  Deals!E2:E<>"Won",
  Deals!E2:E<>"Lost")
```

If nothing's due you'll get an error message, which is the best error message there is.

A few columns to the right, put the total value of your open deals:

```
=SUMIFS(Deals!D2:D,
  Deals!E2:E,"<>Won",
  Deals!E2:E,"<>Lost")
```

For the sign shop that's $17,450: the cafe, the clinic and the school. The formulas are written for Google Sheets. Excel wants full ranges, such as A2:H500, in place of A2:H.

Open the Today tab every morning with your coffee. That habit is the CRM. The sheets just hold it.

## Four signs you've outgrown the template

A sheet can serve you well for a long time. Here's how you'll know it's done:

```graphic
kind: rows
# Stay or switch?
> Two or more of these in one month, and it's time
You both called the same customer this week | [- Switch] | Neither of you had written it down yet
The log stops in the middle of last month | [- Switch] | Nobody has time to type up emails
Someone sorted one column and not the rest | [- Switch] | Dolores is now a school
You have to ask Ray, because it's in his inbox | [- Switch] | The sheet knows the deal, not the conversation
You're the only one using it, and it's up to date | [+ Stay] | Enjoy it. It's free
```

Those four problems have the same cause. A sheet only knows what someone types into it, and typing is the first thing to go in a busy week.

There's a rough sum you can do. Say Ray and Ines each spend 20 minutes a day copying emails and calls into the log. Over 21 working days, that's 14 hours a month between them. If that's your number, a CRM that logs email by itself pays its way quickly. If it's one hour, stay where you are.

## Moving to a real CRM

The nice part about having kept a tidy sheet is that moving takes an afternoon. CRMs import CSV files, and yours already is one.

1. Delete the customers you'd be surprised to hear from.
2. Check that each row has an email address or a phone number.
3. Import People first, then Deals.
4. Connect your email, so the log fills itself from now on.
5. Keep the sheet for a month. Don't edit it.

Several CRMs have a free plan, which is a sensible next step for three people. HubSpot has one, and so does Attio. **[Omniscient](/)** is ours, and it doesn't have a free plan, only a 14-day trial, so it makes sense once you want more than a place to keep names: every email and meeting saved on the customer by itself, follow-ups that go out when a deal sits in "Quoted", and lists of new shops to contact.

![A pipeline board in Omniscient with deals in columns by stage, each with its value and owner](/assets/blog/product/pipeline-board.webp "The Deals sheet after it's grown up")

If you'd like to compare a few, [our guide for founders](/blog/best-crm-for-founders/) covers small-team CRMs, and [this one](/blog/crm-with-automatic-data-entry/) is about CRMs that do the typing.

## Conclusion

Ray doesn't need a system. He needs to remember to call Dolores about the green by Wednesday. One sheet with a date in it does that.

Download the three files, put in the ten deals you're working on right now, and add the first formula. If you're still opening it in March, it was the right template. If the log has gone quiet by then, you'll know exactly what to look for next.

```faq
Q: Is there a free CRM template for Google Sheets?
A: Yes. The three files on this page are free and need no sign-up. Import them into one Google Sheet as People, Deals and Log, then add the two formulas to see what's due today.
Q: Can I use Excel as a CRM?
A: Yes, for one or two people and up to a few hundred contacts. Keep people, deals and conversations on separate sheets, and give each deal a next step with a date.
Q: What should a CRM template include?
A: Names and contact details, who owns the customer, the deals with their value and stage, a next step with a date, and a short log of what was said. More columns usually means fewer rows get filled in.
Q: When should I switch from a spreadsheet to a CRM?
A: When two people contact the same customer by accident, when nobody fills in the log anymore, or when important details are stuck in someone's inbox.
Q: How do I move a CRM spreadsheet into a real CRM?
A: Clean it up, save each sheet as a CSV file and use the CRM's import. Bring in people first and deals second, then connect your email so new conversations are saved automatically.
```

```cta
Upload your sheet and see your customers and deals in a real CRM.
```
