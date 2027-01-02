---
title: "CRM Email Sync: How It Works for Gmail and Outlook"
slug: crm-email-sync
target_keyword: "crm email sync"
meta_description: "How CRM email sync works with Gmail and Outlook: how emails find the right deal, what your colleagues can see, how far back it goes and how to set it up safely."
type: how-to
topic: crm
updated: 2026-12-30
summary: "What happens when you connect Gmail or Outlook to a CRM: matching, history, privacy, and a setup order that keeps private mail private."
---

# CRM Email Sync: How It Works for Gmail and Outlook

Connecting your inbox to your CRM saves a lot of copying and gives your team a full history of every customer. It also raises a fair question: who will be able to read your email?

This guide answers that first, and then covers the rest. You'll learn how emails find the right record, how HubSpot, Pipedrive, Attio and Omniscient handle privacy and past mail, where Gmail and Outlook differ, and how to set up a team of six in a morning.

**CRM email sync connects your Gmail or Outlook account to your CRM so that emails with customers appear on their record without anyone copying them. The CRM matches each email by its address, attaches it to the person, their company and sometimes a deal, and keeps doing that for new mail. You decide what colleagues can see: everything, only that an email happened, or nothing.**

## What happens when you connect your inbox

It's easiest to follow a single email. Say you import espresso machines and pizza ovens and sell them to restaurants. Your rep Nadia receives this:

> **From:** Marco, Trattoria Lucca
>
> **Subject:** Re: the double oven
>
> We'd take it at 11,200 if you can install before the 14th. My brother has to sign, he's cc'd.

Here's what the CRM does with it:

```steps
1. It notices the email: Nadia signed in with Google or Microsoft and gave permission, so the CRM is told about new mail. She doesn't have to forward anything.
2. It checks the addresses: Marco is already a contact. His brother, who's on cc, isn't yet.
3. It finds the company: Both addresses end in the same domain, so the email goes on the restaurant's record.
4. It looks for the deal: If the restaurant has one open deal, the match is clear. With two open deals, the CRM may guess, ask or leave the email off both.
5. It applies the privacy setting: Colleagues see the full text, only the date and names, or nothing.
```

If Nadia shares the full text, anyone who opens the restaurant's record can now see the price, the installation date and the fact that Marco's brother has to sign. A colleague could pick up the deal while she's away.

Everything depends on the email address. A contact without one can't be matched, and a customer who writes from a private Gmail account may be missed, because the gmail.com domain doesn't point to any one company. If that happens, add the second address to the person's record, and later emails will be matched too.

## Who can see your emails?

Many CRMs offer some version of three levels, though the names vary:

```graphic
kind: table
# What a colleague sees of Marco's email
Level | What shows up | Good for
Full email | [+ Price, date, brother] | Customer conversations
Date and people only | [~ Nadia and Marco, Tuesday] | A careful start
Nothing | [- No trace] | Private and HR mail
```

The middle level is a good place to begin. It answers a very common question, "has anybody talked to them lately?", and it keeps the content of each email private. After about two weeks, once people are comfortable, you can discuss sharing full emails with customers. If you ask for full access on the first day, some colleagues may decide not to connect at all, and then the history will have gaps.

The details differ a lot between CRMs. Here's how four of them handle privacy.

### HubSpot

HubSpot works with exclusions. Its [never log list](https://knowledge.hubspot.com/connected-email/add-emails-and-domains-to-the-never-log-list) holds addresses and domains whose emails stay out of the CRM. You keep a personal list, and an admin keeps one for the whole company.

The list isn't retroactive, so fill it in before you connect. Your accountant, your lawyer and your own company's domain are good first entries. This approach suits teams that are happy to share customer email and only need to keep certain senders out.

### Pipedrive

Pipedrive keeps each inbox private by default. A colleague sees an email only when [three things are true](https://support.pipedrive.com/en/article/email-privacy-and-sharing-emails-in-pipedrive): the thread is set to shared, it's linked to a deal or contact, and they have access to that deal or contact.

That's a careful setup, and it means some emails will stay hidden until somebody shares them. Email sync needs the Growth plan or higher.

### Attio

Attio starts new accounts with subject lines, dates and participants visible, and the text hidden. [Full access](https://attio.com/help/reference/email-calendar/sharing-emails) for the whole workspace comes with Plus and above.

Read Attio's own warning before you choose full access. It includes past emails, and some of those may contain password resets.

### Omniscient

Omniscient offers the three levels from the table, set mailbox by mailbox: "Share everything", "Share who and when" or "Keep private". Nadia could share everything with the espresso team while the owner shares only who and when. Starter connects 1 inbox for the whole team and Growth connects 3, so a team of six would pick the three people who write to customers most.

![Inbox sharing in Omniscient: a person chooses between sharing everything, only who and when, or nothing](/assets/blog/product/inbox-sharing.webp "The inbox sharing setting in Omniscient")

Whichever CRM you use, check how it treats subject lines. A subject such as "Re: your medical leave" can reveal something private even when the text is hidden.

## How far back does email sync go?

This varies a lot, so find out before you switch CRMs:

| CRM | Past emails |
|---|---|
| HubSpot | Turning on logging doesn't bring in old emails by itself |
| Pipedrive | You pick a start date, but old emails don't link themselves to newer deals |
| Attio | Brings in history: all undeleted Gmail, or the Inbox and Sent folders in Outlook |
| Omniscient | You choose, from one week to one year |

Past email is what makes a new CRM useful from the first day. For the espresso company, a year of history includes every restaurant that asked for a price last spring and then went quiet. If there are 30 of them, that's a ready list of people to contact again.

## Gmail and Outlook: what's different?

Both use a normal sign-in and a permission screen, so you never give the CRM your password. A few differences can affect your setup:

- **Labels and folders.** Gmail keeps mail in one place and adds labels. Outlook uses separate folders, and a CRM may only read some of them. Attio, for example, syncs only Inbox and Sent from Outlook. If a rule moves customer mail to its own folder, check that the folder is included.
- **Admin approval.** On company Microsoft accounts, you may see "Need admin approval" when you try to connect. This is a normal security setting, and someone in IT has to allow the app once. Google admins can have the same rule.
- **Shared mailboxes.** An info@ or sales@ address often needs its own setup. HubSpot and Attio both say Microsoft 365 shared mailboxes can't be connected as a personal inbox.
- **Older Exchange servers.** If your company runs its own email server, ask the CRM vendor whether it's supported before you buy.

## How to set up email sync for your team

For a team of six, this takes about a morning.

### 1. Agree on the sharing level

Discuss it briefly with everyone who'll connect, and write the decision down where people can find it. People are more willing to connect when they had a say.

### 2. Add the exclusions

Enter your lawyer, accountant, HR contacts, bank and your own company's domain before anyone connects. Some exclusion lists don't apply to emails that are already in the CRM.

### 3. Connect your own inbox first

You'll see exactly what colleagues will see, and you can answer their questions from experience.

### 4. Wait a day, then check five customers

Open five customers you know well. Look for missing emails, emails on the wrong deal, and anything that shouldn't be there.

### 5. Invite everyone else

A short message helps people feel comfortable. You can adapt this one:

```
Hi all, please connect your inbox to the CRM today
(Settings, then Email).

What the team will see: the date and who was on it.
The text stays private. We'll talk about that again in
two weeks.

What stays out: mail with our lawyer, accountant, bank
and each other.

Want something else kept out? Add it before you connect,
or ask me. No reason needed.
```

The last line matters. Some people have personal reasons for keeping an address out, and they shouldn't have to explain them.

## Common problems and how to fix them

**The same email appears twice.** This can happen when two colleagues were both on the email and both inboxes are connected. Many CRMs recognize it as one. If yours doesn't, check whether someone still uses a BCC address or a browser extension that logs emails as well.

**An email is on the wrong deal.** It's most likely when a customer has two open deals. Pipedrive, for one, doesn't link automatically in that case, because it can't tell which deal is meant. Move the email by hand. If it keeps happening with the same customer, check whether the two deals should be one.

**The CRM fills up with people you don't know.** Some CRMs create a contact for everyone you've emailed, suppliers and services included. Look for the setting that controls this, and choose an option such as "only people you have written to".

**The sync has stopped.** A changed password or a departed colleague can break the connection. Check once a month when each inbox last synced, because an empty timeline can look the same as a customer who hasn't written.

**Notes are missing.** Email sync only covers email. Calls, site visits and conversations at trade fairs still need a short note, or a tool that takes notes from calls.

## What you can do once your email is synced

The first benefit is that nobody has to copy emails into the CRM. The second is larger: your CRM now knows what customers have written, so you can use that information.

You can hand an account to a colleague with its full history, see which customers are waiting for an answer, and find older requests worth following up. How much of this is automatic depends on the CRM.

### Omniscient

[Omniscient](/product/email-sync/) is an agentic CRM for B2B teams. It syncs Gmail, Outlook and other mailboxes over IMAP, and its AI agent, Otto, works with what those emails say. Here's what happens to Marco's email about the double oven.

#### It's filed on the restaurant and the deal

New mail arrives every few minutes. Omniscient saves Marco and his brother as people at Trattoria Lucca and links the thread to the open deal. In the Emails list, each subject shows its company, the people on it and the date, so Nadia's colleagues can find the oven price without asking her.

![The emails page in Omniscient, with the company, people and date beside each email](/assets/blog/product/emails-list.webp "Customer emails in one list, each with its company")

You decide who gets added. In the sync settings, you choose whose emails create contacts, whether personal addresses such as gmail.com count, which meetings to track and how far back to read. The Do not track box takes addresses or whole domains, such as your lawyer's.

![Sync settings in Omniscient with options for who gets added, which meetings to track, how far back to read and a Do not track box](/assets/blog/product/sync-settings.webp "Set the exclusions before the first sync")

For this business, turning on personal addresses makes sense, because many small restaurants write from Gmail.

#### You see what needs a reply

Incoming mail is labeled Lead, Customer, Pitch, Notification or Other, and threads waiting on you are marked "Needs reply". On Starter and Growth, fixed rules do the sorting. With the AI add-on, Otto also labels the emails those rules can't place, which otherwise stay without a label. It can draft the answer from the thread and your documents. For Marco, that's a reply that confirms 11,200 and the installation date, and asks his brother to sign. You edit it and send it from Omniscient or Gmail.

Otto also suggests changes to the deal from the email. Here it would be an amount of 11,200 and a close date before the 14th, each with Marco's sentence beside it.

#### You can ask about old emails

Ask, "Which restaurants asked about installation dates this month?" and you get a list with the email behind each name. "Which restaurants asked for an oven price last spring and didn't buy?" would find the 30 from the example above, as long as you synced a full year.

#### You can use it inside Gmail

The Chrome extension lists everyone in the email you're reading and shows who's saved. Click Marco to see his past emails, notes and open deal, or press Save next to his brother.

![The Omniscient side panel next to an open email in Gmail, listing the two people in it, one saved and one new](/assets/blog/product/extension-gmail.webp "The side panel, open next to Gmail")

Here's what belongs to email sync, and the plan for each part:

- **Gmail, Outlook and IMAP sync (Starter):** 1 inbox for the team, or 3 on Growth
- **Calendar sync (Starter):** all meetings, or only those with people outside your company
- **Three sharing levels (Starter):** chosen by the person who owns each mailbox
- **Morning digest (Starter):** one email each weekday with meetings, emails to answer and deals that need attention
- **Chrome extension (free):** people and deals beside Gmail
- **Drafts, answers and deal updates (AI add-on):** written by Otto, and sent or saved by you

Omniscient starts at $19 a month for the whole team, and email sync is on that plan. Otto is an add-on, at $20 a month for each person who uses it. It's a good fit for B2B sales teams of a few people that want email, outreach and deals together.

There are three cases where another tool fits better. A team where all six people need their inbox synced would go past the 3 that Growth connects. Teams that need more than a year of past email should look at Attio. A support team of ten people answering one info@ address will be better served by a help desk.

```try
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=crm-email-sync&start=crm
```

## Conclusion

Email sync works best when privacy comes first. Agree on a sharing level, add your exclusions, and connect one inbox before you invite the team. Colleagues can then see when a customer last heard from you, and private mail stays private.

Once it's running, look up a customer you haven't spoken to since spring. There may be a question in there that's still waiting for an answer, and a kind reply is a good way to start again.

```faq
Q: What is CRM email sync?
A: A connection between your email account and your CRM. Emails with customers appear on their record automatically, matched by email address, so nobody has to copy or forward them.
Q: Can your boss read all your emails if you connect your inbox?
A: That depends on the sharing setting in your CRM. Many let you share only the date and participants, or keep certain addresses out completely. Check it before you connect.
Q: What's the difference between email sync and BCC?
A: With BCC you add a special address to each email you want saved, so it only works when you remember. Sync covers incoming and outgoing mail without you doing anything.
Q: Does CRM email sync work with Outlook?
A: Yes, many CRMs support Microsoft 365, including HubSpot, Attio and Omniscient. An IT admin may need to approve the app once, and older Exchange servers and shared mailboxes aren't always supported.
Q: Will disconnecting your inbox delete the synced emails?
A: It varies by CRM. Some keep what's already there and some remove it. Look it up in the help pages before someone leaves the company, because that's when it matters.
```

```cta
Connect Gmail or Outlook, choose what's shared and see who's waiting on you. Try Omniscient free.
```
