---
title: "How to Share and Export Outlook Contacts (2027)"
slug: how-to-share-outlook-contacts
target_keyword: "share outlook contacts"
meta_description: "Share an Outlook contacts folder with a coworker, fix the current sharing error, send contact cards, or export a CSV from new, classic and web Outlook."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Which Outlook you have decides how sharing works. Steps for classic, new and web, plus the workaround for the current sharing error."
---

# How to Share and Export Outlook Contacts (2027)

You can give a coworker your Outlook contacts in three ways: share a folder that stays up to date, send a few contact cards, or export a file. This guide has the steps for each one, along with a workaround for an error that currently affects sharing in classic Outlook.

The steps depend on your version of Outlook, so check that first. If you see a **File** tab at the top left, you have classic Outlook. If there's no File tab, you have new Outlook. If you open your email in a browser, you're using Outlook on the web.

**To share Outlook contacts with a coworker, use classic Outlook: open People, click your contacts folder, then Home > Share Contacts, add the person and send. Both of you need a Microsoft Exchange account, which many company accounts are. In new Outlook, open People and choose Export contacts to save a CSV file you can send. Outlook on the web can export too, but it can't open a shared contacts folder.**

## What You Can Do in Each Outlook

```graphic
kind: table
# Sharing and exporting, by version
You want to | Classic Outlook | New Outlook | Outlook on the web
Share a folder that stays current | [+ Yes] | [~ Use classic] | [- Not supported]
Send a few contact cards | [+ Yes] | [~ Use classic] | [~ Use classic]
Export a CSV file | [+ Yes] | [+ Yes] | [+ Yes]
Import a CSV file | [+ Yes] | [+ Yes] | [+ Yes]
```

"Use classic" means that Microsoft's guide for the task is written for classic Outlook. If your company has moved you to new Outlook, classic may still be installed. Press Start, type Outlook and look for **Outlook (classic)**, or ask your IT team.

If you're not sure which method you need, start with what your coworker will do with the contacts:

```tree
# Choose how to share your contacts
Do they need a list that stays current?
  Yes: Do you both have Exchange accounts?
    Yes: Share a folder from classic Outlook
    No: Export a CSV file
  No: How many contacts do they need?
    A few: Send contact cards
    The whole list: Export a CSV file
```

## Share a Contacts Folder in Classic Outlook

Say you work in a property management office with six people. Most of the contractor, tenant and owner contacts are in one colleague's Outlook, and she retires in May. If she shares her folder now, everyone sees the same list, including any corrections she makes.

```steps
1. Open People: Click People in the navigation bar.
2. Pick the folder: Click the contacts folder you want to share.
3. Start sharing: Click Home, then Share Contacts.
4. Choose who: In the To box, pick the person from your company's address list.
5. Send: You can ask to see their contacts too, if you tick that box. Click Send, then OK.
```

The other person gets an email and clicks **Open this Contacts folder**. From then on, the list appears under **Shared Contacts** in their People view.

The steps are the same for someone outside your company, but your company's sharing policy has to allow it. If you get an error right away, the policy may be the reason, and an administrator can change it.

Before you share, look through the folder and move any private contacts to another one, because the other person will see everything in it.

### If you get an error when you share

Some people currently get an error when they send the sharing invitation for their main Contacts folder in classic Outlook. Microsoft says a change on its side causes it. Its notice, last updated on November 4, 2026, lists the fix as rolling out.

Until the fix reaches you, you can give the permission by hand:

1. Right-click the **Contacts** folder and choose **Properties**.
2. Open the **Permissions** tab.
3. Add the person and choose what they may do.
4. Click **OK** and tell them it's done, since they won't get an email.

The other person then opens it with **File > Open & Export > Other User's Folder**. They pick your name, choose **Contacts** as the folder type and click **OK**.

### Decide what they may do

Outlook shows a list of permission levels. For many offices, these two are enough:

- **Reviewer** can only look. It suits everyone who just needs the phone numbers.
- **Editor** can add, change and delete. It's safest to give this to one or two people, so the list stays consistent.

To change or remove access later, click the folder in People, then **Folder > Folder Permissions**. Choose the person and pick a new level, or set it to **None** to take their access away.

## Send a Few Contacts as Cards

If you only need to pass on three contacts, cards are quicker than a shared folder. In classic Outlook:

1. Open **People** and select the contact. Hold Ctrl to select several.
2. In the Share group, click **Forward Contact > As a Business Card**.
3. Outlook puts them in a new email. Add the address and send.

The other person can save them in Outlook, Gmail or Apple Mail. If you'd prefer an email without pictures of the cards, choose **As an Outlook Contact** instead.

## Export Outlook Contacts to a CSV File

A CSV is a plain table that most contact apps can read. It's useful for a move, a backup, a mail merge or a coworker who uses new Outlook. Keep in mind that it's a copy, so changes you make later won't appear in it.

**New Outlook**

1. Click **People** on the left. If it isn't there, look under **More apps**.
2. Click **Export contacts** at the top.
3. Choose the folder and click **Export**. You'll find the file in Downloads.

**Outlook on the web and Outlook.com**

1. Click **People** on the left.
2. Click **Manage contacts > Export contacts**.
3. Choose **All contacts** or one folder, then click **Export**.

**Classic Outlook**

1. Click **File > Open & Export > Import/Export**.
2. Choose **Export to a file**, then **Comma Separated Values**.
3. Select the contacts folder. The wizard does one folder at a time.
4. Choose where to save it, then click **Finish**.

Classic Outlook doesn't show a message when it's done. The progress window closes, and the file is in the folder you chose.

You can also choose which details to include, which helps if your contacts have private notes. On the last screen in classic Outlook, click **Map Custom Fields**, then **Clear Map**, and drag over only the fields you want, such as name, company, email and phone.

## Import the File on the Other Side

In new Outlook, go to **People > Import contacts > Browse**, pick the file, then click **Import**. On the web, the path is **People > Manage contacts > Import contacts**.

Two problems are common here, and both can be avoided.

**Broken letters.** If "Jürgen" arrives as "JÃ¼rgen", the file isn't saved as UTF-8, a text format that covers all alphabets. Outlook shows a few sample names before it imports, so read those first. If they look wrong, cancel and open the file in Excel through **Data > From Text/CSV**. Then save it as **CSV UTF-8**.

**Duplicates.** Classic Outlook asks what to do about people who are already in the folder, and its default is to allow duplicates. Choose **Do not import duplicate items** if your existing list is the better one, or **Replace duplicates** if the file is newer.

If you open the CSV to check it, close it without saving. Microsoft recommends this because Excel can change the file enough to break the import. When you need to correct something, work on a copy.

## Keep Contacts When Someone Leaves

A shared folder belongs to a mailbox, so it can disappear when that mailbox is removed. The emails that explain each relationship can go with it.

In the property office example, it helps to do three things before May. Export the colleague's contacts, import them into a mailbox that will stay, and ask her to add notes to the twenty people the office works with most. This takes an hour or so and needs no extra software.

If your contacts are customers, and several people sell to them, a CRM can keep that history for you. [Omniscient](/) is an agentic CRM for teams that sell to other businesses. It [connects to Outlook](/product/email-sync/), and it saves the people you write to as shared records with their company, emails and meetings.

To set it up, press **Connect email**, type the work address and choose **Continue with Microsoft**. You then pick how far back to read, from 1 week to 1 year.

![Omniscient's Connect email window with a work address recognized as Microsoft and a Continue with Microsoft button](/assets/blog/product/connect-microsoft.webp "Microsoft's own sign-in is the next step, in any version of Outlook")

Say a colleague is leaving in May. Connect her mailbox in April and read back a full year. Everyone she emailed or met for work is then a person in the CRM, with the threads on their record. Colleagues can read those threads if her mailbox is set to **Share everything**. Before her last day, filter People by owner, tick everyone who's hers and use bulk edit to give them a new owner. The next person to call can read what was last agreed, which an exported CSV doesn't show.

![The People table in Omniscient with three people ticked and a bar of bulk actions above them](/assets/blog/product/bulk-edit.webp "Tick several people to change a field, such as the owner, for all of them")

For contacts she saved but never emailed, export the CSV as described above and add it under Settings, Imports. The plan shows which column goes to which field, and people who are already there only get their blank fields filled.

Starter is $19 a month for the whole team and connects 1 inbox. Growth is $69 and connects 3, so a bigger office would pick the mailboxes that talk to customers most.

For an office that mainly needs a contractor list, a shared folder and a careful handover are enough. If you'd like to compare CRMs, start with [CRMs that fill themselves in](/blog/crm-with-automatic-data-entry/), because they keep contacts up to date without extra typing.

## Conclusion

Check which Outlook you have, then choose the method that fits. A shared folder from classic Outlook is best for a coworker who needs a list that stays current, and a CSV file covers most other cases.

If Share Contacts shows an error, use the Permissions tab until Microsoft's fix reaches you. Once your coworker has access, ask them to look up one or two people, so you both know it worked. We hope the handover goes smoothly.

```faq
Q: Can you share contacts in new Outlook?
A: Microsoft's guide for sharing a contacts folder is written for classic Outlook. In new Outlook, you can export your contacts to a CSV file and send that, or open classic Outlook to share the folder.
Q: Why can't your coworker see the contacts you shared?
A: They may be using Outlook on the web, which doesn't support shared contacts folders. Ask them to open classic Outlook and look under Shared Contacts.
Q: Do you need Exchange to share Outlook contacts?
A: Yes, both people need a Microsoft Exchange account to share a contacts folder. If you don't have one, export a CSV file or send contact cards.
Q: How do you export Outlook contacts to Gmail?
A: Export a CSV file from Outlook, then open Google Contacts and click Import. Check a few people afterwards, because some details may end up in the notes.
Q: Can you export only one contact?
A: The export wizard in classic Outlook works on whole folders. For a single person, use Forward Contact and send them as a business card.
```

```cta
Connect an Outlook mailbox to Omniscient and keep up to a year of customer emails on shared records.
```
