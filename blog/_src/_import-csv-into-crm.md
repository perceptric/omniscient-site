---
title: "How to Import a CSV Into a CRM? Step-by-Step Guide (2027)"
slug: import-csv-into-crm
target_keyword: "import csv into crm"
meta_description: "Import a CSV into your CRM without duplicates or broken dates: how to clean the file, map the columns, test five rows first, and undo it if it goes wrong."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to get a spreadsheet into your CRM: the clean-up, the five-row test, the steps in four CRMs and how to undo a bad import."
---

# How to Import a CSV Into a CRM? Step-by-Step Guide (2027)

Importing a CSV takes only a few clicks in most CRMs. The preparation decides whether you end up with clean records or with duplicates, broken dates and phone numbers in the wrong field.

This guide walks you through the whole job: cleaning the file, matching the columns, running a small test and importing in HubSpot, Pipedrive, Attio or Omniscient. It also covers how to reverse an import that went wrong. The example is a list of 412 people whose badges were scanned at a trade show.

**To import a CSV into a CRM, clean the file first: one header row, one row per person, separate columns for first name, last name, email and company, and one date format. Import five rows as a test and look at them in the CRM. Then upload the full file, match each column to a field, choose how duplicates are handled, and check the total afterwards.**

## Common problems in a CSV file

Say your company builds trade show booths, and these are three rows from your badge scanner:

```
Name,Email,Co,Phone,Date,Note
"Ortiz, Marisol",m.ortiz@fenwick.example,Fenwick Boats,0049 171 555 0142,4/5/27,wants 6x3 stand
marisol ortiz,M.Ortiz@fenwick.example,FENWICK BOATS INC,,05.04.2027,see prev
Dev,,Harlow & Sons,555-0188,4/5/27,call back
```

They show four problems that turn up in many exported lists:

- **Duplicates:** Marisol appears twice, because two colleagues scanned her badge.
- **Mixed name formats:** the first and last name share one column, in two different orders.
- **Unclear dates:** "4/5/27" could be April 5 or May 4, depending on the country.
- **Missing details:** Dev has no last name and no email address.

After cleaning, the same rows look like this:

```graphic
kind: table
# The same rows, ready to import
First name | Last name | Email | Company | Met on
Marisol | Ortiz | m.ortiz@... | Fenwick Boats | 2027-04-05
Dev | [~ Missing] | [~ Missing] | Harlow & Sons | 2027-04-05
```

Move incomplete rows like Dev's to a second file called "needs a look". You can fill in the gaps there without holding up the rest of the import.

## Clean the file first

Make a copy of the file and work on that, so you always have the original to go back to. Then go through these steps:

```steps
1. Keep one header row: Delete any title, logo or empty line above it. The first row should hold the column names and nothing else.
2. Split the names: Put first name and last name in their own columns. In Google Sheets, Data, then Split text to columns does most of the work.
3. Tidy the emails: Make them lowercase and remove spaces. Sort by this column, so blanks and typos sit together.
4. Remove duplicates: In Google Sheets, go to Data, Data cleanup, Remove duplicates, and choose the email column. Move any useful notes to the row you're keeping before you do.
5. Use one date format: Write dates as 2027-04-05. With the year first, the day and month are much harder to mix up.
6. Protect the phone numbers: Spreadsheets often remove leading zeros and plus signs. Set the column to plain text before you paste numbers in.
7. Add a source column: Write "Boat Show, April 2027" in every row, so you can find these records later or reverse the import.
8. Save as CSV, UTF-8: This keeps accents intact. In another encoding, José can turn into JosÃ©.
```

In the example, 57 of the 412 rows were duplicate scans and 31 had no email. That leaves 324 clean rows to import and 31 for the "needs a look" file.

Next, delete the columns you won't use. A badge scanner may export fields such as "Badge ID" and "Hall", and each column you keep needs a matching field in the CRM.

### Use AI to clean the file

An AI chat app can do much of this for you. Give it the file with an instruction like this:

> Split the names into first and last name, make the emails lowercase and write dates as YYYY-MM-DD. List the duplicates but don't delete them. If something is missing, leave it blank.

Check ten rows against the original afterwards. Before you upload customer data to any AI app, make sure your company's rules allow it.

## Match each column to a field

Most CRMs store people, companies and deals separately, while one row in your file may describe all three. Decide where each column belongs before you upload:

| Your column | Goes to | What to check |
|---|---|---|
| First name, Last name | Person | Keep them in two columns |
| Email | Person | Many CRMs use it to find duplicates |
| Job title | Person | Badges often shorten these |
| Company | Company | "Fenwick Boats" and "Fenwick Boats Inc" can become two records |
| Website | Company | The most reliable way to match companies |
| Wants 6x3 stand | Note, or a deal | Keep it where your sales team will see it |
| Source | Person | Create the field before you import |

If your file has no website column, you can create one from the emails, since the part after the @ is usually the company's domain. Leave out personal addresses such as gmail.com. Otherwise, people from unrelated companies may be grouped under one company called Gmail.

You don't need a deal for every row. Import the people first, then create deals for those who asked for something specific. In the example, that's 38 of the 324.

## Test with five rows

Copy the header and five rows into a new file. Choose rows that are likely to cause trouble: a name with an accent, a long note, a missing phone number and someone who's already in your CRM.

Import that small file, open all five records and check:

- Is the name in the right fields?
- Did the date come out as April?
- Is the person linked to the company?
- Was the existing contact updated, or do you now have two?

If something is off, you only have five records to put right before you correct the file. Finding the same mistake after the full import means repairing 324.

## How to import a CSV in four CRMs

### HubSpot

If your file contains only contacts, you can use the [quick import](https://knowledge.hubspot.com/import-and-export/import-contacts-quick-import):

1. Go to **Data Management**, then **Data Integration**, and click **Import data**.
2. Choose **Quick import (contacts only)** and add your file. You can also paste straight from a spreadsheet.
3. Check each column, and pick or create a property for any that isn't matched.
4. Name the import, tick the consent box and click **Finish import**.

If the file includes companies or deals, use the advanced import instead. HubSpot accepts .csv, .xlsx and .xls files with one sheet, and it matches contacts by email.

### Pipedrive

1. Open the account menu, then **Tools and apps**, **Import data**, **Import from spreadsheet**.
2. Choose what's in the file: people, organizations or deals.
3. Upload it. Pipedrive checks for missing headers and other common problems.
4. Match the columns, and drag any that weren't recognized to the right field.
5. Review the preview, choose what to do with duplicates, and click **Start import**.

Pipedrive has two features that help when something goes wrong. Rows that fail come back in a [skip file](https://support.pipedrive.com/en/article/importing-data-into-pipedrive-with-spreadsheets) with the reason for each, and a global admin can revert an import within 48 hours. Files can have up to 200,000 rows.

### Attio

Attio accepts [CSV files only](https://attio.com/help/reference/imports-exports/csv-imports/import-data-into-attio-via-csv), with up to 100,000 rows and 100 columns. To bring in people along with their companies, import the file into People. Deals need a second import.

Empty cells are skipped, so they won't erase information you already have. If your file has no company domains, import the people with their email addresses, and Attio creates the companies from those.

### Omniscient

[Omniscient](/integrations/) is an agentic CRM for B2B sales teams: it keeps companies, people and deals, finds new leads and sends outreach. Its AI agent, Otto, reads your CSV and suggests where each column belongs.

A file can be up to 4 MB, with 5,000 rows and 150 columns. The 324 clean rows from the boat show fit in one go, and a longer list has to be split.

#### Import the file

1. If a column has no match yet, add the field first. Open **Settings**, **Data model**, People, then **New field**. For this file, that's "Met on" as a date and "Source" as a select.
2. Open **Settings**, then **Imports**, and add the CSV.
3. Read the plan. At the top it says how many companies and people are new. Below, each column has sample values from your file and the field it goes to.
4. Change any match that's wrong. "Co" should go to Company name, and "wants 6x3 stand" to a field such as Request.
5. Start the import.

![An import plan in Omniscient for contacts.csv: six new companies, six new people, and each column matched to a field with sample values](/assets/blog/product/import-csv.webp "The plan shows sample values and how many rows are filled for every column")

Run the five-row file through the same steps before the full one. The plan for it should say "5 new people", or fewer if someone is already in your CRM.

#### What happens to people you already have

Records that are already in Omniscient only get their blank fields filled. Say your CRM lists a customer as "Director of Events" and her badge says "Events". Her title stays as it is, and "Met on" is added because it was empty.

"Fenwick Boats" and "Fenwick Boats Inc" can still end up as two companies if neither row has a website. Open one of them, choose to merge, and search for the other. The history from both is kept, and the values on the record you started from stay. A merge can't be undone, so check the two names first.

![The Merge into Lumen Health window in Omniscient with a search box for finding the duplicate](/assets/blog/product/merge-duplicate.webp "The duplicate's history moves over, and the values you already have stay")

If the whole import looks wrong, **Undo import** removes everything it added. You can then correct the file and start again.

#### Write to the 38 people who asked for something

Open People, press the filter button and filter by your Request field and by Source. Save that as a view called "Boat show, wants a quote", so the whole team can open it. Then tick everyone in it and add them to a workflow that sends your follow-up from your own mailbox, Monday to Friday between 9 and 5 in each person's time zone.

![The filter menu on the Companies table in Omniscient, with a search box and a list of fields to filter by](/assets/blog/product/filter-menu.webp "Any field you imported can be used as a filter afterwards")

Names like "Dev" at Harlow & Sons can be completed in the browser. Open the company's website with the Chrome extension on, pick a department, and look for him among the people who work there, with their work emails.

Here are the Omniscient features that help most with imported contacts:

- **CSV import with Undo (free):** blank fields filled, existing values kept
- **Custom fields (free):** text, number, date, select, currency, relation and more
- **Bulk edit, filters and saved views (free):** up to 30 filters and 5 sorts in one view
- **Trash (free):** deleted records can be restored for 30 days
- **Import from another CRM (free):** HubSpot, Salesforce, Attio and Pipedrive, without a CSV
- **Outreach (Starter):** unlimited emails from 1 inbox, or 3 on Growth, which stop when someone replies
- **Email grades:** A, B, D or F for how safe an address is to send to, which is useful for emails typed from badges

Importing costs nothing. Starter is $19 a month for the whole team when you want email sync and outreach. Omniscient suits a B2B team that wants its imported contacts, outreach and deals in one CRM. If you need to load a million rows or update records every night, use an API or a data pipeline instead of a file import. For one file of 50,000 rows, Pipedrive or Attio will take it without splitting.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=import-csv-into-crm&start=crm
```

## Choose how duplicates are handled

Read this setting carefully, because it decides what happens to the records you already have. Most CRMs offer some version of these choices when a person already exists:

- **Skip the row:** your existing record stays as it is, but any new information in the file is lost.
- **Fill in blanks only:** new details are added and existing ones are kept. This is the best choice for most imports.
- **Overwrite:** values from the file replace what's in the CRM. Use it only when you know the file is more accurate.

For example, an existing customer may have visited your booth. Your CRM lists her as "Director of Events", with her direct number, while her badge only says "Events". Overwriting would replace a good job title with a weaker one.

## How to undo a bad import

If the results look wrong, pause before you import a corrected file. Adding a second set of records on top makes the first problem harder to find.

1. **Look for an undo option.** Many CRMs keep a history of imports, and some let you reverse one.
2. **If there isn't one, filter by your source column.** "Boat Show, April 2027" shows you the records that came from the file.
3. **Check before you delete.** Some of those people may have been in your CRM already, so remove only the new records. Then correct the file, test five rows and import again.

Before a very large import, export what's in your CRM. It takes a few minutes and gives you a copy to restore from.

## What to do after the import

Contact new leads while they still remember meeting you. On the same day, write to the 38 people who asked for something, and mention their request in the first line. The other 286 can get a short, friendly note later that week.

Then set aside half an hour for the "needs a look" file. Some of those rows are worth the effort: Harlow & Sons has a phone number and a note asking for a call back, so one call could fill in the rest.

Once you've cleaned one file this way, save your column layout as a template. The next import should take less time.

```faq
Q: What format should a CSV file be in for a CRM?
A: One header row, one record per row, one piece of information per column, and saved as CSV with UTF-8 encoding. Use a single date format such as 2027-04-05 throughout.
Q: How do you avoid duplicates when importing contacts?
A: Remove duplicates in the file by email first. Then choose a setting that updates existing records or fills their blank fields instead of creating new ones.
Q: Can you import an Excel file into a CRM?
A: HubSpot and Pipedrive accept Excel files. Others, such as Attio, take CSV only. You can save any Excel sheet as a CSV.
Q: Why are the accents broken after an import?
A: The file was saved in a different encoding. Open the original, save it again as CSV UTF-8, and import that one.
Q: Can you undo a CRM import?
A: In some CRMs, for a limited time. Pipedrive lets a global admin revert one within 48 hours. Otherwise, filter by a source or import tag and delete the new records.
```

```cta
Add your spreadsheet to Omniscient, check where every column goes, and undo the import if it isn't right.
```
