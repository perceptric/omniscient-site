---
title: "How to Import a CSV Into a CRM? Step-by-Step Guide (2027)"
slug: import-csv-into-crm
target_keyword: "import csv into crm"
meta_description: "Import a CSV into your CRM without duplicates or broken dates: how to clean the file, map the columns, test five rows first, and undo it if it goes wrong."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to get a spreadsheet into your CRM: the ten-minute clean-up, the five-row test, the steps in four CRMs and how to undo a bad import."
---

# How to Import a CSV Into a CRM? Step-by-Step Guide (2027)

The file is called badge_scans_FINAL_v2.csv. It has 412 rows. Three days at a trade show, sore feet, and this is what came home.

Now somebody has to get it into the CRM before the leads forget which booth you were. The import itself is five clicks. The trouble is that an import does precisely what the file says, 412 times, very fast. If the phone numbers are in the notes column, you'll have 412 people with a phone number in their notes.

So the trick is to spend ten minutes on the file and two on a test. Then the five clicks are boring, and boring is what you want from an import.

**To import a CSV into a CRM, clean the file first: one header row, one row per person, separate columns for first name, last name, email and company, and one date format. Import five rows as a test and look at them in the CRM. Then upload the full file, match each column to a field, choose how duplicates are handled, and check the total afterwards.**

## What's Wrong With Your File?

Something is. It's never personal. Say you build booths for other companies' trade shows, and these are three rows from your scanner:

```
Name,Email,Co,Phone,Date,Note
"Ortiz, Marisol",m.ortiz@fenwick.example,Fenwick Boats,0049 171 555 0142,4/5/27,wants 6x3 stand
marisol ortiz,M.Ortiz@fenwick.example,FENWICK BOATS INC,,05.04.2027,see prev
Dev,,Harlow & Sons,555-0188,4/5/27,CALL HIM
```

There's quite a lot in there:

- Marisol is in twice, once shouting. Two colleagues scanned her.
- "Name" is one column, in two different orders.
- April 5 or May 4? It depends on who's reading.
- Dev has no last name and no email. He does have capital letters.

Afterwards it looks like this:

```graphic
kind: table
# The same rows, ready to import
First name | Last name | Email | Company | Met on
Marisol | Ortiz | m.ortiz@... | Fenwick Boats | 2027-04-05
Dev | [~ Missing] | [~ Missing] | Harlow & Sons | 2027-04-05
```

Dev goes into a second file, called "needs a look". More on him later.

## Ten Minutes on the File

Make a copy first. Always work on the copy.

```steps
1. One header row: Delete the title, the logo and the empty line above it. The first row should be column names and nothing else.
2. Split the names: First name and last name in their own columns. In Google Sheets, Data, then Split text to columns gets you most of the way.
3. Tidy the emails: Lowercase, no spaces. Sort by this column, because blanks and typos then sit together.
4. Remove the doubles: In Google Sheets it's Data, Data cleanup, Remove duplicates. Choose the email column. Before you do, move any useful notes to the row you're keeping.
5. One date format: Use 2027-04-05. Year first can't be misread by an American, a German or a computer.
6. Protect the phone numbers: Spreadsheets love to eat leading zeros and plus signs. Set the column to plain text before you paste numbers in.
7. Add a source column: Write "Boat Show, April 2027" in every row. In a year this will be the most useful column you have.
8. Save as CSV, UTF-8: Otherwise José becomes JosÃ©, and he'll notice.
```

Of the 412 rows, 57 were people scanned twice, and 31 had no email. That leaves 324 clean ones to import, and 31 for the "needs a look" file.

Then delete columns. The scanner exports "Badge ID", "Scanner battery" and "Hall". You'll never use them, and every column you bring needs a home.

If you'd rather not do this by hand, an AI chat app is good at it. Give it the file and say: "Split names, lowercase emails, dates as YYYY-MM-DD, list duplicates but don't delete them, and don't invent anything that's missing." Then check ten rows. Mind your company's rules on where customer data may go before you paste it anywhere.

## Which Column Goes Where?

CRMs keep people, companies and deals in separate drawers. One row in your file often holds all three, and the import has to split it. Decide this before you upload:

| Your column | Goes to | Watch out for |
|---|---|---|
| First name, Last name | Person | Two columns, never one |
| Email | Person | It's how the CRM spots duplicates |
| Job title | Person | Badges shorten these |
| Company | Company | "Fenwick Boats" and "Fenwick Boats Inc" become two |
| Website | Company | The best way to match companies |
| Wants 6x3 stand | Note, or a deal | Too good to lose in a long text |
| Source | Person | Create the field first |

If your file has no website column, make one from the emails. Everything after the @ is usually the company's domain. Leave out gmail.com and its friends, or you'll be the proud owner of a company named Gmail with 40 employees.

Should every row become a deal? No. Someone who took a pen isn't a deal. Import the people, then create deals for the ones who asked for something. At this show, that was 38 of the 324.

## Test With Five Rows

Copy the header and five rows into a new file. Pick awkward ones: an accent in the name, a long note, a missing phone number, someone who's already in your CRM.

Import that. Then open all five in the CRM and look.

- Is the name in the right fields?
- Did the date come out as April?
- Is the person linked to the company?
- Did the one you already had get updated, or do you now have two?

Something will be off. It takes two minutes to delete five records and fix the file. It takes a weekend to fix 324.

## The Steps in Your CRM

### HubSpot

For contacts only, there's a [quick import](https://knowledge.hubspot.com/import-and-export/import-contacts-quick-import):

1. Go to **Data Management**, then **Data Integration**, and click **Import data**.
2. Choose **Quick import (contacts only)** and add your file. You can also paste straight from a spreadsheet.
3. Check each column, and pick or create a property for any that isn't matched.
4. Name the import, tick the consent box and click **Finish import**.

If the file has companies or deals as well, use the advanced import. HubSpot takes .csv, .xlsx and .xls files with one sheet, and it matches contacts by email.

### Pipedrive

1. Open the account menu, then **Tools and apps**, **Import data**, **Import from spreadsheet**.
2. Say what's in the file: people, organizations, deals.
3. Upload it. Pipedrive checks for missing headers and other common problems.
4. Match the columns. Drag any that weren't recognized.
5. Look at the preview, choose what to do with duplicates, and click **Start import**.

Two nice touches: rows that fail come back in a [skip file](https://support.pipedrive.com/en/article/importing-data-into-pipedrive-with-spreadsheets) with the reason for each, and a global admin can revert an import within 48 hours. Files can have up to 200,000 rows.

### Attio

Attio takes [CSV files only](https://attio.com/help/reference/imports-exports/csv-imports/import-data-into-attio-via-csv), up to 100,000 rows and 100 columns. For people with their companies, import into People. If you have deals too, that's a second import. Empty cells are skipped, so they won't wipe out what's already there. If your file has no company domains, bring in the people with their emails, and Attio creates the companies from the email addresses.

### Omniscient

In [Omniscient](/integrations/), our CRM, open Settings, then Imports, and drop the file in. Otto looks at the columns, suggests where each one goes and shows a few values from each, so you can see whether "Co" really is the company. Before anything is saved, you get a plan: this many new companies, this many new people. Records you already have only get their blank fields filled.

![An import plan in Omniscient for a contacts file: six new companies, six new people, and each column matched to a field with sample values](/assets/blog/product/import-csv.webp "The plan before the import, with every column matched")

After that, industry, size and location fill in for the companies. If you have a million rows and nightly updates, though, a file is the wrong tool, and so is this. Use the API or a data pipeline.

After the import, you can add new people one at a time with the Chrome extension. It saves them from LinkedIn and fills in their company and work email.

![A saved person in the Omniscient side panel with their work email and job details filled in](/assets/blog/product/extension-filled-in.webp "Saved from LinkedIn, with the details filled in")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=import-csv-into-crm&start=crm
```

## What About Duplicates?

This is the setting to read slowly. Most CRMs offer some version of three choices when a person already exists:

- **Skip the row.** Safe, but new information is lost.
- **Fill in blanks only.** Nearly always the right answer.
- **Overwrite.** The file wins. Only do this if the file is truly better than your CRM, and a badge scanner's file isn't.

Think about an existing customer who stopped by your booth. In your CRM she's "Director of Events", with her direct number. On her badge it says "Events". Overwrite, and you've just made your data worse, politely and at scale.

## If It Went Wrong

It happens. Stop, and don't import a corrected file on top, because then you have two problems.

1. Look for the undo. Many CRMs keep a history of imports, and some let you reverse one.
2. If there's none, filter by your source column. "Boat Show, April 2027" gives you exactly the records that came in. That's another reason for that column.
3. Delete those, fix the file, test five rows, and go again.

Before a really big import, export what you have. It takes a minute and you'll sleep better.

## Then Do Something With It

An imported list goes stale quickly. By the second week, Marisol has talked to nine booth builders and remembers two.

So on the same day, write to the 38 who asked for something, with the thing they asked for in the first line. The other 286 can get a short friendly note this week.

And Dev. "CALL HIM" was obviously important to somebody. Harlow & Sons has a phone number and probably one Dev. Take the "needs a look" file, give it half an hour, and call him.

```faq
Q: What format should a CSV file be in for a CRM?
A: One header row, one record per row, one piece of information per column, and saved as CSV with UTF-8 encoding. Use a single date format such as 2027-04-05 throughout.
Q: How do I avoid duplicates when importing contacts?
A: Remove doubles in the file by email first. Then choose a setting that updates existing records or fills their blank fields instead of creating new ones.
Q: Can I import an Excel file into a CRM?
A: HubSpot and Pipedrive accept Excel files. Others, such as Attio, take CSV only. You can save any Excel sheet as a CSV.
Q: Why are the accents broken after my import?
A: The file was saved in a different encoding. Open the original, save it again as CSV UTF-8, and import that one.
Q: Can I undo a CRM import?
A: In some CRMs, for a limited time. Pipedrive lets a global admin revert one within 48 hours. Otherwise, filter by a source or import tag and delete those records.
```

```cta
Drop in your spreadsheet and see where every column goes before you import. Try Omniscient free.
```
