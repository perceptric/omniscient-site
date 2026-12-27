---
title: "How to Share and Export Outlook Contacts (2027)"
slug: how-to-share-outlook-contacts
target_keyword: "share outlook contacts"
meta_description: "Share an Outlook contacts folder with a coworker, fix the current sharing error, send contact cards, or export a CSV from new, classic and web Outlook."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Which Outlook you have decides how sharing works. Steps for classic, new and web, plus the workaround for the current sharing error."
---

# How to Share and Export Outlook Contacts (2027)

The first question isn't how. It's which Outlook.

There are three of them now, all called Outlook, all blue, all with an envelope. Two people at neighboring desks can follow the same instructions and one of them won't have the button. A lot of the frustration around sharing Outlook contacts comes from that.

So look at the top left of your window. If you see a **File** tab, you're in classic Outlook. If there isn't one, you're in new Outlook. If you're in a browser, that's Outlook on the web.

**To share Outlook contacts with a coworker, use classic Outlook: open People, click your contacts folder, then Home > Share Contacts, add the person and send. Both of you need a Microsoft Exchange account, which is what a lot of company accounts are. In new Outlook, open People and choose Export contacts to save a CSV file you can send. Outlook on the web can export too, but it can't open a shared contacts folder.**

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

"Use classic" there means Microsoft's guide for it is written for classic Outlook. If your company has moved you to the new one, ask IT whether classic is still installed. It often is: press Start, type Outlook and look for **Outlook (classic)**.

## Share a Contacts Folder in Classic Outlook

Picture a property management office with six people. Contractors, tenants, owners, the man who knows where the water main is. Most of it lives in Ingrid's Outlook, and Ingrid retires in May.

Sharing her folder now means the others see the real list, with her corrections in it, for as long as she's there.

```steps
1. Open People: Click People in the navigation bar.
2. Pick the folder: Click the contacts folder you want to share.
3. Start sharing: Click Home, then Share Contacts.
4. Choose who: In the To box, pick the person from your company's address list.
5. Send: You can ask to see their contacts too, if you tick that box. Click Send, then OK.
```

They get an email and click **Open this Contacts folder**. From then on Ingrid's list sits under **Shared Contacts** in their People view.

To share with somebody outside the company, the steps are the same, but your company's sharing policy has to allow it. If you get an error straight away, that's usually why, and only an administrator can change it.

Before you share, scroll through the folder once and move out anyone private. Ingrid's sister doesn't need to be in the office system.

### If you get an error when you share

This one's current, and it isn't you. Some people get an error when they send the sharing invitation for their main Contacts folder in classic Outlook, because of a change on Microsoft's side. Microsoft listed the fix as rolling out when we read its notice, last updated on November 4, 2026.

Until it reaches you, give the permission by hand:

1. Right-click the **Contacts** folder and choose **Properties**.
2. Open the **Permissions** tab.
3. Add the person and choose what they may do.
4. Click **OK** and tell them it's done, since they won't get an email.

The other person then opens it with **File > Open & Export > Other User's Folder**. They pick your name, choose **Contacts** as the folder type and click **OK**.

### Decide what they may do

You'll see a list of permission levels. For most offices the choice comes down to two:

- **Reviewer** can look. Give this to everyone who only needs the phone numbers.
- **Editor** can add, change and delete. Give this to one or two people.

To change or remove access later, click the folder in People, then **Folder > Folder Permissions**. Choose the person and set the level to **None** to take it away.

## Send a Few Contacts as Cards

For three contacts, a shared folder is overkill. In classic Outlook:

1. Open **People** and select the contact. Hold Ctrl to select several.
2. In the Share group, click **Forward Contact > As a Business Card**.
3. Outlook puts them in a new email. Add the address and send.

The other person can save them in Outlook, Gmail or Apple Mail. If you'd rather not have pictures of the cards in the email, choose **As an Outlook Contact** instead.

## Export Outlook Contacts to a CSV File

Use this for a move, a backup, a mail merge, or a coworker on new Outlook. It's a copy, so changes you make tomorrow won't be in it.

**New Outlook**

1. Click **People** on the left. If it isn't there, look under **More apps**.
2. Click **Export contacts** at the top.
3. Choose the folder and click **Export**. The file lands in Downloads.

**Outlook on the web and Outlook.com**

1. Click **People** on the left.
2. Click **Manage contacts > Export contacts**.
3. Choose **All contacts** or one folder, then click **Export**.

**Classic Outlook**

1. Click **File > Open & Export > Import/Export**.
2. Choose **Export to a file**, then **Comma Separated Values**.
3. Select the contacts folder. The wizard does one folder at a time.
4. Choose where to save it, then click **Finish**.

There's no "done" message in classic Outlook. The little progress window closes, and that's it. Look in the folder you chose before you do it a second time.

In classic Outlook you can also choose which details leave the building. On the last screen, click **Map Custom Fields**, then **Clear Map**, and drag over only the ones you want: name, company, email, phone. It's worth the minute if there are private notes in there.

## Import the File on the Other Side

In new Outlook: **People > Import contacts > Browse**, pick the file, then **Import**. On the web it's **People > Manage contacts > Import contacts**.

Two things go wrong here, and both are easy to avoid.

**Broken letters.** If "Jürgen" arrives as "JÃ¼rgen", the file isn't in UTF-8, a text format that knows all alphabets. Outlook shows you a few sample names before it imports, so read them. If they look wrong, cancel, open the file in Excel through **Data > From Text/CSV**, and save it as **CSV UTF-8**.

**Doubles.** Classic Outlook asks what to do about people who are already there. Its default is to allow duplicates. Choose **Do not import duplicate items** if the list you have is the better one, or **Replace duplicates** if the file is newer.

And don't "just quickly" fix something in the CSV and save it. Microsoft itself recommends closing the file without saving, because Excel can change it enough to break the import. Work on a copy.

## What Happens When Ingrid Retires?

A shared folder belongs to a mailbox. When the mailbox goes, the folder tends to go with it, and so does everything around it: the emails, the calls, and why the roofer won't work for number 14 anymore.

So before May, the office should export her contacts, import them into a mailbox that stays, and have her spend an hour adding notes to the twenty people who matter most. No software required.

If your contacts are customers, and several people sell to them, that's where a CRM comes in. [Omniscient](/) is ours. It connects to [Outlook as well as Gmail](/product/email-sync/), and the people each of you writes to end up on one shared record with the emails and meetings on it. When someone leaves, that history stays with the team.

![A person's record in Omniscient's people list](/assets/blog/product/people-list.webp "Everyone's contacts in one list")

It's for teams that sell to other businesses. For a property office with a contractor list, a shared folder and a decent handover are plenty. If you do want to compare CRMs, start with [CRMs that fill themselves in](/blog/crm-with-automatic-data-entry/), because a CRM people have to type into ends up emptier than Ingrid's folder.

## Conclusion

Check which Outlook you have, then choose. A coworker who needs a living list gets a shared folder from classic Outlook. Everyone else gets a CSV.

If the Share button throws an error, use the Permissions tab and carry on with your day.

```faq
Q: Can I share contacts in new Outlook?
A: Microsoft's guide for sharing a contacts folder is written for classic Outlook. In new Outlook, you can export your contacts to a CSV file and send that, or open classic Outlook to share the folder.
Q: Why can't my coworker see the contacts I shared?
A: They may be using Outlook on the web, which doesn't support shared contacts folders. Ask them to open classic Outlook and look under Shared Contacts.
Q: Do I need Exchange to share Outlook contacts?
A: Yes, both people need a Microsoft Exchange account to share a contacts folder. If you don't have one, export a CSV file or send contact cards.
Q: How do I export Outlook contacts to Gmail?
A: Export a CSV file from Outlook, then open Google Contacts and click Import. Check a few people afterwards, because some details may land in the notes.
Q: Can I export only one contact?
A: The export wizard in classic Outlook works on whole folders. For a single person, use Forward Contact and send them as a business card.
```

```cta
Want your team's contacts and emails on one record? Try Omniscient free.
```
