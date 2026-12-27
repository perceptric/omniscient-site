---
title: "How to Mail Merge in Outlook? Step-by-Step Guide (2027)"
slug: mail-merge-outlook
target_keyword: "mail merge outlook"
meta_description: "Mail merge in Outlook step by step: which Outlook you need, the Excel list, the Word steps, a test run, sending limits and what to do when nothing gets sent."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Send a personal email to a whole list with Word and Outlook, and avoid the mistakes that reach all of them at once."
---

# How to Mail Merge in Outlook? Step-by-Step Guide (2027)

The first surprise about mail merge in Outlook is that you do it in Word.

The second one is newer. If your Outlook has been switched to the new version, the merge can't send from it, and the guide you followed was probably written before that mattered.

So let's sort out which Outlook you have, then do the merge properly, once, with a test. A mail merge is a wonderful tool and also the fastest way to call 140 people "Dear First_Name".

**To mail merge in Outlook, put your contacts in an Excel sheet, write the email in Word, connect the sheet under Mailings, then Select Recipients, insert the fields, preview, and choose Finish & Merge, then Send E-mail Messages. On Windows you need classic Outlook for this. New Outlook can send separate copies to each person, but without personal details from your contacts.**

## Which Outlook do you have?

| You have | What you can do |
|---|---|
| Classic Outlook for Windows | The full merge with Word, with names and any other field |
| New Outlook for Windows | Separate copies of one message, all with the same text |
| Word for Mac | The full merge, with slightly different buttons |

Not sure? New Outlook has a toggle in the top right corner of the window. To get classic Outlook back, click that toggle. You can switch back for good, or choose **Use classic Outlook this time** for just this job. You can also find it in the Start menu as "Outlook (classic)".

If the toggle isn't there, classic Outlook may not be installed, or your IT team decides which one you get. Ask them before you spend an evening on it.

## Step 1: Make the list in Excel

Say you supply flooring, and you're inviting 140 fitters to try out a new adhesive at your warehouse. You know most of them by first name, and most have a usual branch.

Your sheet needs one row per person and one column per thing you want to mention:

| First name | Email | Branch | Last product |
|---|---|---|---|
| Dean | dean@... | Leeds | oak herringbone |
| Aneta | aneta@... | York | vinyl tile |
| Colin | colin@... | Leeds | carpet tile |

A few minutes here save a lot of red cheeks later:

- **Put the column names in the first row**, each one different. They become your fields in Word.
- **Keep the list on the first sheet** of the file.
- **Make sure every row has an email address.**
- **Format ZIP codes and phone numbers as text**, or Excel will quietly eat the leading zeros.
- **Read the first name column from top to bottom.** You're looking for "DEAN", "Mr", "D." and the person whose first name is a company.
- **Write the "Last product" column so it fits in a sentence.** "Oak herringbone" works. "OAK-HB-14MM-BRSH" doesn't.

## Step 2: Write the email in Word

Open a blank document and write it as you'd write it to one of them. Here's the invitation, before the fields go in:

> Hi Dean,
>
> We've got a new adhesive in that you can walk on after two hours. I didn't believe it either, so on Thursday, May 6 we're laying a floor in the York warehouse and standing on it before lunch.
>
> You bought oak herringbone from us last time, so bring your awkward questions about that.
>
> There's breakfast from 7. Shall I count you in?

It ends in a question on purpose. A merge that asks something gets answers. A merge that announces something gets filed.

## Step 3: Start the merge and connect your list

In Word on Windows:

```steps
1. Choose the type: Go to Mailings, then Start Mail Merge, then E-mail Messages.
2. Pick your list: Go to Mailings, then Select Recipients, and choose your Excel file.
3. Leave people out if you need to: Edit Recipient List lets you sort, filter and untick rows.
4. Save the document: The link to your list is saved with it.
```

You can also start from your Outlook contacts. In classic Outlook, go to People, select the names, and choose Home, then Mail Merge. I'd still use Excel. Contact cards tend to contain whatever somebody typed in 2019.

## Step 4: Put the fields in

Delete "Dean" and choose **Insert Merge Field**, then First name. Do the same for the product. Word shows each field between little double arrows, like «First_name».

```graphic
kind: cols
# One document, 140 different emails
col: In Word | [= You write it once]
~ Hi «First_name»,
~ You bought «Last_product» from us last time
~ ...at the warehouse in York on May 6
col: In Dean's inbox | [+ He gets this]
+ Hi Dean,
+ You bought oak herringbone from us last time
+ ...at the warehouse in York on May 6
```

There's also a ready-made Greeting Line if you're writing "Dear Mr. Smith" letters.

Two tips. Select the field name and format it like the text around it, since fields sometimes arrive in their own font. And keep it to one or two fields. "Hi Dean, as a valued Leeds oak herringbone customer" is how you let someone know a machine is talking.

## Step 5: Preview, then test on yourself

Click **Preview Results** and go through the people with the arrows. Look at the shortest name, the longest product and anyone with an empty cell.

Then do the thing most people skip. Make a copy of your list with three rows, all with your own email address and different details. Merge to that first. Now you'll see in a real inbox:

- which address it was sent from
- whether the spacing survived
- what the subject looks like on a phone

Ten minutes. It's the difference between a nice Thursday and 140 apologies.

## Step 6: Send it

Reconnect the real list, check that classic Outlook is your default mail program, and then:

1. Choose **Finish & Merge**, then **Send E-mail Messages**.
2. In the **To** box, pick the column with the email addresses.
3. Type the subject. It's the same for everyone.
4. Leave the format on **HTML**.
5. Under **Send records**, choose All, or a range such as 1 to 20.
6. Click **OK**.

That range is useful. Send to the first 20, wait for replies and bounces, and do the rest after lunch.

On a **Mac**, the last part is called **Finish & Merge**, then **Merge to E-Mail**, then **Mail Merge To Outbox**. If it's grayed out, you haven't set a default email program yet.

## What you can't do

Word sends each person their own message, and that's all it does:

- **No CC or BCC.**
- **No attachments** on Windows. Put the file online and link to it.
- **No fields in the subject.** Everyone gets the same one.
- **No follow-up.** It doesn't know who answered. You'll be the one going through the inbox with a list.

And new Outlook's version is simpler still. Write the message, click the arrow next to **Send** and choose **Start mail merge**. Everybody gets their own copy and can't see the others, but it doesn't fill in personal fields from your contacts. For "the office is closed on Friday", that's perfect.

## How many can you send?

For work accounts on Microsoft 365, Microsoft lists 10,000 recipients a day and 30 messages a minute per mailbox. Anything faster than that waits its turn, so our 140 invitations would take about five minutes.

On a personal Outlook.com address with a Microsoft 365 subscription, it's 5,000 recipients a day, and at most 1,000 people you've never written to before. Without a subscription, or with a new account, it's lower.

Those are ceilings, though, and no target. Microsoft itself says Exchange Online isn't designed for bulk mail. For a newsletter to 4,000 people, use a newsletter tool with an unsubscribe link. Strangers can also report you as spam, and enough of those reports will hurt your normal email.

## When it doesn't work

| What happens | What to check |
|---|---|
| Word says it's done, but nothing was sent | You're probably in new Outlook. Switch to classic and make it the default |
| "Send E-mail Messages" does nothing or is gray | No default email program is set |
| Everyone is called «First_name» | You typed the arrows by hand. Insert the field from the menu |
| Your Outlook contacts won't load | Outlook has to be the default program and the same version as Word |
| A name or product is missing | That cell is empty. Fix the sheet, not the email |

## Other ways to do it

**Gmail** has mail merge built in on several paid Google plans, including Business Standard and Workspace Individual. It takes its details from a Google Sheet, adds an unsubscribe link by itself, and handles up to 1,500 recipients a day. Like Word, it can't put a field in the subject.

**A CRM** makes sense once you're doing this every month and you care who answered. [Omniscient](/product/outreach/), our own, sends from the Gmail or Microsoft 365 mailbox you already use, fills in names from the record, and stops writing to somebody once they reply. It's for sales follow-ups. For a monthly newsletter it's the wrong tool, and [HubSpot](/blog/hubspot-crm-review/) is a better place to look.

![The People list in Omniscient, with each contact's email address, job title and company in columns](/assets/blog/product/people-list.webp "When the list lives in the CRM, there's no spreadsheet to clean")

For 140 fitters and one warehouse breakfast, Word is fine. Really.

## Conclusion

Check that you're in classic Outlook, clean the first name column, and send three to yourself before you send 140 to other people.

And keep the Word file. Next time you open it, say Yes when it asks about the connection, and half the job is already done.

```faq
Q: Can you do a mail merge in Outlook without Word?
A: In part. New Outlook has Start mail merge under the arrow next to Send, which gives each person their own copy of the same text. For names and other personal details you need Word with classic Outlook, or another tool.
Q: Does mail merge work with the new Outlook?
A: Word's mail merge needs classic Outlook to send. New Outlook has its own simpler option without fields from your contacts. You can switch back to classic with the toggle in the top right corner.
Q: Can I add an attachment to a mail merge?
A: Word on Windows doesn't attach files to the messages. Upload the file and put a link in the text. A link is also kinder to people reading on a phone.
Q: Can recipients see each other in a mail merge?
A: No. Each person gets a separate message with only their own address on it.
Q: Can I personalize the subject line?
A: Not with the standard Word merge. You type one subject for everyone, so write one that fits them all.
```

```cta
Send personal follow-ups from your own mailbox, and see who answered.
```
