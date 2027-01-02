---
title: "How to Mail Merge in Outlook? Step-by-Step Guide (2027)"
slug: mail-merge-outlook
target_keyword: "mail merge outlook"
meta_description: "Mail merge in Outlook step by step: which Outlook you need, the Excel list, the Word steps, a test run, sending limits and what to do when nothing gets sent."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Send a personal email to a whole list with Word and Outlook, and avoid the mistakes that reach all of them at once."
---

# How to Mail Merge in Outlook? Step-by-Step Guide (2027)

A mail merge lets you write one email and send it to a whole list, with each person's own name and details filled in. This guide takes you through it from start to finish: checking your version of Outlook, preparing the list, writing the message, testing it and sending it.

The version matters more than it used to. You write the merge in Word, and Word sends it through Outlook. If your computer has moved to new Outlook, Word can't send from it, and you'll need to switch back to classic Outlook for this job.

**To mail merge in Outlook, put your contacts in an Excel sheet, write the email in Word, connect the sheet under Mailings, then Select Recipients, insert the fields, preview, and choose Finish & Merge, then Send E-mail Messages. On Windows you need classic Outlook for this. New Outlook can send separate copies to each person, but without personal details from your contacts.**

## Which Outlook do you have?

| You have | What you can do |
|---|---|
| Classic Outlook for Windows | The full merge with Word, with names and any other field |
| New Outlook for Windows | Separate copies of one message, all with the same text |
| Word for Mac | The full merge, with slightly different buttons |

If you aren't sure, look at the top right corner of the window. New Outlook has a toggle there, and clicking it takes you back to classic. You can switch back for good, or choose **Use classic Outlook this time** for this one job. Classic is also in the Start menu as "Outlook (classic)".

If you don't see the toggle, classic Outlook may not be installed, or your IT team may decide which version you use. Check with them first, since the steps below depend on it.

```graphic
kind: rows
# Which method suits your email?
Everyone gets the same text | [= New Outlook] | Start mail merge sends each person a separate copy
You want names or other details filled in | [+ Word] | Works with classic Outlook. The steps are below
You use Gmail for work | [= Gmail] | Mail merge is built in on several paid Google plans
You send every month and track replies | [= CRM] | Follow-ups and replies are kept with the contact
```

## Step 1: Make the list in Excel

Say you supply flooring, and you're inviting 140 fitters to try a new adhesive at your warehouse. You know most of them by first name, and you know what each one bought last.

Your sheet needs one row for each person and one column for each detail you want to mention:

| First name | Email | Branch | Last product |
|---|---|---|---|
| Dean | dean@... | Leeds | oak herringbone |
| Aneta | aneta@... | York | vinyl tile |
| Colin | colin@... | Leeds | carpet tile |

Any mistake in the sheet will show up in the emails, so it's worth spending a few minutes on these checks:

- **Put the column names in the first row**, each one different. They become your fields in Word.
- **Keep the list on the first sheet** of the file.
- **Make sure every row has an email address.** Word can't send to an empty cell.
- **Format ZIP codes and phone numbers as text**, because Excel drops leading zeros from numbers.
- **Read the first name column from top to bottom.** Look for names in capitals, initials, titles such as "Mr" and company names in the wrong column.
- **Write the "Last product" column so it fits in a sentence.** "Oak herringbone" reads well. A product code such as "OAK-HB-14MM-BRSH" doesn't.

## Step 2: Write the email in Word

Open a blank document and write the message as if it were going to one person. You'll add the fields later. Here's the invitation for one fitter:

> Hi Dean,
>
> We have a new adhesive that you can walk on after two hours. On Thursday, May 6, we're laying a test floor with it at the York warehouse, and you're welcome to come and try it.
>
> You bought oak herringbone from us last time, so we can also show you how it works with that.
>
> We start at 7 and breakfast is included. Would you like to come?

Try to end with a question that's easy to answer, as this one does. It tells people what you'd like them to do next, and their replies show you who's interested.

## Step 3: Start the merge and connect your list

In Word on Windows:

```steps
1. Choose the type: Go to Mailings, then Start Mail Merge, then E-mail Messages.
2. Pick your list: Go to Mailings, then Select Recipients, and choose your Excel file.
3. Leave people out if you need to: Edit Recipient List lets you sort, filter and untick rows.
4. Save the document: The link to your list is saved with it.
```

You can also start from your Outlook contacts. In classic Outlook, go to People, select the names, and choose Home, then Mail Merge. Excel is usually the better choice, because you can see every name and detail in one view and correct them before you send.

## Step 4: Put the fields in

Delete "Dean" and choose **Insert Merge Field**, then First name. Do the same for the product. Word shows each field between double arrows, like «First_name».

```graphic
kind: cols
# One document, 140 different emails
col: In Word | [= You write it once]
~ Hi «First_name»,
~ You bought «Last_product» from us last time
~ ...at the York warehouse on May 6
col: In Dean's inbox | [+ What he receives]
+ Hi Dean,
+ You bought oak herringbone from us last time
+ ...at the York warehouse on May 6
```

If you're writing something more formal, Word also has a ready-made Greeting Line for openings such as "Dear Mr. Smith".

Two details help the result look natural. Select each field name and format it like the text around it, since fields can arrive in a different font. Then keep to one or two fields per email. A sentence with a name, a branch and a product in it tends to read like a template, which is the impression you're trying to avoid.

## Step 5: Preview, then test on yourself

Click **Preview Results** and use the arrows to go through the people on your list. Look at the shortest name, the longest product and anyone with an empty cell.

Next, send yourself a test. Make a copy of your list with three rows, all with your own email address and different details, and merge to that first. In your inbox you can then check:

- which address it was sent from
- whether the spacing and fonts look right
- how the subject line looks on a phone

It takes about ten minutes. Once the real merge goes out, a mistake reaches everyone on the list, so this is the best moment to catch one.

## Step 6: Send it

Reconnect the real list, check that classic Outlook is your default mail program, and then:

1. Choose **Finish & Merge**, then **Send E-mail Messages**.
2. In the **To** box, pick the column with the email addresses.
3. Type the subject. It's the same for everyone.
4. Leave the format on **HTML**.
5. Under **Send records**, choose All, or a range such as 1 to 20.
6. Click **OK**.

The range is a useful safety step. Send to the first 20, look at the replies and bounces, and send the rest later that day if everything is fine.

On a **Mac**, the last part is called **Finish & Merge**, then **Merge to E-Mail**, then **Mail Merge To Outbox**. If it's grayed out, you haven't set a default email program yet.

## What you can't do

A Word merge sends each person their own message. It has four limits to plan around:

- **No CC or BCC.** If a colleague needs a copy, add them to the list as their own row.
- **No attachments** on Windows. Put the file online and link to it.
- **No fields in the subject.** Everyone gets the same one, so write a line that suits the whole list.
- **No follow-up.** Word doesn't know who answered, so you'll need to check replies against your list yourself.

New Outlook's own version is simpler. Write the message, click the arrow next to **Send** and choose **Start mail merge**. Everybody gets their own copy and can't see the others, but it doesn't fill in personal fields from your contacts. It suits a notice that's the same for everyone, such as "the office is closed on Friday".

## How many can you send?

For work accounts on Microsoft 365, Microsoft lists 10,000 recipients a day and 30 messages a minute per mailbox. Anything faster than that waits its turn, so the 140 invitations in our example would take about five minutes.

On a personal Outlook.com address with a Microsoft 365 subscription, it's 5,000 recipients a day, and at most 1,000 people you've never written to before. Without a subscription, or with a new account, it's lower.

It's best to stay well below those limits. Microsoft itself says Exchange Online isn't designed for bulk mail. For a newsletter to 4,000 people, use a newsletter tool with an unsubscribe link. People who don't know you may report the email as spam, and enough reports can make it harder for your everyday email to reach the inbox.

## When it doesn't work

| What happens | What to check |
|---|---|
| Word says it's done, but nothing was sent | You're probably in new Outlook. Switch to classic and make it the default |
| "Send E-mail Messages" does nothing or is gray | No default email program is set |
| Everyone is called «First_name» | The arrows were typed by hand. Insert the field from the menu |
| Your Outlook contacts won't load | Outlook has to be the default program and the same version as Word |
| A name or product is missing | That cell is empty. Fix it in the sheet and preview again |

## Other ways to do it

Word is a good choice for an occasional email to people who know you. If you send often, or need to see who replied, one of these may save you time.

### Gmail

Gmail has mail merge built in on several paid Google plans, including Business Standard and Workspace Individual. It takes its details from a Google Sheet, adds an unsubscribe link by itself, and handles up to 1,500 recipients a day. Like Word, it can't put a field in the subject.

### A CRM

A CRM makes sense once you're doing this every month and you'd like to track the replies. [Omniscient](/product/outreach/) is one option, and you can start from the same Excel sheet:

1. **Bring in the list.** Save the sheet as a CSV file and import it. Each column is matched to a field, such as Full name or Company, and you can correct a match before you start.
2. **Connect Outlook.** Sign in with Microsoft once, and emails go out from your own address.
3. **Write the email in a workflow.** Put {{first_name}} and {{company}} where Word would have merge fields. Then add a wait of, say, four days and a second email.
4. **Add the people from your list.** Up to 2,000 can go in at once.

The difference from Word comes after you send. When a fitter answers, the reply is saved on their record and the second email is canceled for them. Everyone who hasn't answered still gets it. The workflow counts who was sent each email and who replied, so there's no list to check by hand:

![The Runs tab of a workflow in Omniscient, showing 9 emails sent and 3 replies, and the next step and date for each person still in it](/assets/blog/product/workflow-runs.webp "Sent and replied counts, with the people who are still waiting for the next email")

It's slower than a merge on purpose. A work mailbox sends 100 outreach emails a day by default, so 140 invitations would take two days. That suits sales follow-ups, and it makes Omniscient the wrong tool for a monthly newsletter, where [HubSpot](/blog/hubspot-crm-review/) is a better place to look. Sending from one Outlook mailbox is on the Starter plan, at $19 a month for the whole team.

For a single invitation to 140 fitters, Word does the job, and there's nothing more to buy.

## Conclusion

A good mail merge comes down to three things: classic Outlook, a clean list and a test. Check your version, read through the first name column, and send three copies to yourself before you send 140 to other people.

Keep the Word file when you're done. Next time you open it, say Yes when it asks about the connection to your list, and you can reuse the same setup with a new message. We hope your first one goes smoothly.

```faq
Q: Can you do a mail merge in Outlook without Word?
A: In part. New Outlook has Start mail merge under the arrow next to Send, which gives each person their own copy of the same text. For names and other personal details you need Word with classic Outlook, or another tool.
Q: Does mail merge work with the new Outlook?
A: Word's mail merge needs classic Outlook to send. New Outlook has its own simpler option without fields from your contacts. You can switch back to classic with the toggle in the top right corner.
Q: Can you add an attachment to a mail merge?
A: Word on Windows doesn't attach files to the messages. Upload the file and put a link in the text. A link also keeps the email small, which helps people reading on a phone.
Q: Can recipients see each other in a mail merge?
A: No. Each person gets a separate message with only their own address on it.
Q: Can you personalize the subject line?
A: Not with the standard Word merge. You type one subject for everyone, so write one that fits them all.
```

```cta
Send personal follow-ups from your own mailbox, and see who answered.
```
