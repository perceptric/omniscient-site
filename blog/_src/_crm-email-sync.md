---
title: "CRM Email Sync: How It Works for Gmail and Outlook"
slug: crm-email-sync
target_keyword: "crm email sync"
meta_description: "How CRM email sync works with Gmail and Outlook: how emails find the right deal, what your colleagues can see, how far back it goes and how to set it up safely."
type: how-to
topic: crm
updated: 2026-12-27
summary: "What happens when you connect Gmail or Outlook to a CRM: matching, history, privacy, and a setup order that avoids awkward surprises."
---

# CRM Email Sync: How It Works for Gmail and Outlook

"Before I click this, can everybody see my email?"

It's the first question anyone asks when you want them to connect an inbox to the CRM, and it's the right one. Somewhere in there is a message to a doctor, a complaint about a colleague and a job application from two years ago.

The answer is "it depends on one setting, and you should look at that setting before you click". This guide is about that setting, and about the rest of what goes on behind the button.

**CRM email sync connects your Gmail or Outlook account to your CRM so that emails with customers appear on their record without anyone copying them. The CRM matches each email by its address, attaches it to the person, their company and sometimes a deal, and keeps doing that for new mail. You decide what colleagues can see: everything, only that an email happened, or nothing.**

## What Happens When You Connect

Follow one email. You import Italian espresso machines and pizza ovens and sell them to restaurants. Your rep Nadia gets this:

> **From:** Marco, Trattoria Lucca
>
> **Subject:** Re: the double oven
>
> We'd take it at 11,200 if you can install before the 14th. My brother has to sign, he's cc'd.

Here's its journey:

```steps
1. The CRM notices it: You signed in with Google or Microsoft and gave permission, so the CRM is told about new mail. Nothing is forwarded.
2. It looks at the addresses: Marco is already a contact. His brother, on cc, isn't.
3. It finds the company: Both addresses end in the same domain, so the email goes on the restaurant's record.
4. It decides about the deal: One open deal for that restaurant means an easy choice. Two open deals means it guesses, asks or leaves it off.
5. It applies your privacy setting: The team sees the full text, or just the date and names, or nothing.
```

Now anyone who opens the restaurant's record sees the price, the date and the brother. Nadia could be on a plane.

All of this hangs on the email address. That's why a contact without one is nearly useless to a sync, and why Marco writing from his private Gmail account confuses it. The domain says gmail.com, which belongs to about everybody. Add that second address to his record once, and he's found from then on.

## Who Sees What?

Most CRMs have some version of three levels. The names vary.

```graphic
kind: table
# What a colleague sees of Marco's email
Level | What shows up | Good for
Full email | [+ Price, date, brother] | Customer conversations
Date and people only | [~ Nadia and Marco, Tuesday] | A careful start
Nothing | [- No trace] | Private and HR mail
```

My advice: start in the middle. "Date and people only" makes everyone comfortable, and it already answers the question asked most, which is "has anybody talked to them lately?" After two weeks, when people have seen that nothing embarrassing turned up, move to full emails for customers. If you begin with "we can all read everything", half the team won't connect, and a sync with half the inboxes tells half the story.

The details differ a lot between CRMs, so here's how a few handle it.

**HubSpot** doesn't have three levels in quite this way. It has a [never log list](https://knowledge.hubspot.com/connected-email/add-emails-and-domains-to-the-never-log-list): addresses and domains whose emails stay out of the CRM. You keep a personal one and an admin keeps one for the whole company. It isn't retroactive, so fill it in first. Your accountant, your lawyer, your landlord and your own domain are a good beginning.

**Pipedrive** keeps each inbox private. A colleague sees an email only when [three things are true](https://support.pipedrive.com/en/article/email-privacy-and-sharing-emails-in-pipedrive): the thread is set to shared, it's linked to a deal or contact, and they have access to that deal or contact. Email sync needs the Growth plan or higher.

**Attio** starts new accounts at subject lines, dates and participants, with the text hidden. [Full access](https://attio.com/help/reference/email-calendar/sharing-emails) for the workspace comes with Plus and above. Read their own warning before you choose it: it includes past emails, and those may include password resets.

**Omniscient**, our CRM, has the three levels from the table: everything, only that it happened, or nothing. Each person connects their own inbox and picks for themselves.

![Inbox sharing in Omniscient: a person chooses between sharing everything, only who and when, or nothing](/assets/blog/product/inbox-sharing.webp "The setting to look at before anyone connects")

Think about subject lines as well, whichever CRM you use. "Re: your medical leave" tells the whole story without its body.

## How Far Back Does It Go?

Somewhere between "not at all" and "every email you never deleted", and you should find out which before you switch CRMs.

| CRM | Past emails |
|---|---|
| HubSpot | Turning on logging doesn't bring in old emails by itself |
| Pipedrive | You pick a start date, but old emails don't link themselves to newer deals |
| Attio | Brings in history: all undeleted Gmail, or the Inbox and Sent folders in Outlook |
| Omniscient | You choose, up to a year |

History is what makes a new CRM useful on its first day instead of its fourth month. For the espresso company, a year of email is every restaurant that asked for a price last spring and then went quiet. There may be 30 of them. Nobody remembers all 30, but the inbox does.

## Gmail and Outlook: What's Different?

Less than you'd think. Both use a normal sign-in and a permission screen. You never give the CRM your password. A few differences do bite:

- **Labels and folders.** Gmail keeps mail in one big pile with labels on top. Outlook has real folders, and a CRM may only read some of them. If you have a rule that moves customer mail to a folder called "Customers", check it's included. With Attio, for example, only Inbox and Sent sync from Outlook.
- **Admin approval.** On company Microsoft accounts, you may see "Need admin approval" when you try to connect. Nothing's broken. Someone in IT has to allow the app once. Google admins can have the same rule.
- **Shared mailboxes.** An info@ or sales@ address often needs its own setup, or can't be connected as a personal inbox. HubSpot and Attio both say Microsoft 365 shared mailboxes don't work that way.
- **Old Exchange servers.** If your email runs on a server in a cupboard, ask before you buy.

## Set It Up Without Drama

This takes a morning for a team of six.

1. **Pick the sharing level together.** Two minutes in a meeting. Write it down where people can find it.
2. **Add the exclusions first.** Lawyer, accountant, HR, the bank, and your own company's domain.
3. **Connect one inbox.** Yours. Being first is only fair.
4. **Wait a day, then open five customers you know.** Are the emails there? On the right deal? Is there anything that shouldn't be?
5. **Let the rest connect.** Send them this:

```
Hi all, please connect your inbox to the CRM today
(Settings, then Email).

What the team will see: the date and who was on it.
Not the text. We'll talk about that again in two weeks.

What stays out: mail with our lawyer, accountant, bank
and each other.

Want something else kept out? Add it before you connect,
or ask me. No reason needed.
```

"No reason needed" is worth more than the rest of the message.

## Things That Go Wrong

**The same email shows up twice.** Two of you were on it, and both inboxes are connected. Good CRMs recognize it as one. If yours doesn't, look for old habits: a BCC address someone still uses, or a browser extension that's logging as well.

**It lands on the wrong deal.** Typical when a customer has two open deals. Pipedrive, for one, doesn't link automatically in that case, because it can't know. Move it by hand and carry on. If it happens every day, you may have two deals that should be one.

**Your CRM fills up with strangers.** Some CRMs create a contact for everyone you've ever emailed, including the parking company. Look for the setting that controls this and choose "only people I've written to", or something close to it.

**It quietly stopped.** Someone changed a password or left the company, and the connection dropped. Once a month, check when each inbox last synced. An empty timeline looks just like a quiet customer.

**Nobody types notes anymore.** That's the plan, mostly. But calls, site visits and what Marco said at the trade fair aren't in any inbox. Sync covers email. It doesn't cover the rest of the job.

## What You Can Do Once It Works

The dull win is that nobody copies emails into the CRM. The better one is that the CRM knows what customers wrote, so you can use it.

In [Omniscient](/product/email-sync/), emails that need an answer move to the top, with the deal beside each one. You can have a reply drafted from the history and send it yourself from Gmail or Outlook. And you can ask: "Which restaurants asked about installation dates this month?" You get the list, with the email behind each name.

![The emails page in Omniscient, with the company, people and date beside each email](/assets/blog/product/emails-list.webp "Customer emails in one list, each with its company")

It's not a shared support inbox, though. If ten people answer one info@ address all day, you want a help desk, and the CRM can sit next to it.

You can see all this from inside Gmail as well. The Chrome extension lists everyone in the email you're reading and opens their record next to it.

![The Omniscient side panel next to an open email in Gmail, listing the people in it](/assets/blog/product/extension-gmail.webp "The side panel, open next to Gmail")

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
Try Omniscient free | https://app.tryomniscient.com/signup?utm_source=article&utm_medium=crm-email-sync&start=crm
```

## So, Can Everybody See It?

Only if you say so. Open the sharing setting, pick the middle option, add your exclusions and connect your own inbox first.

Then look up a customer you haven't thought about since spring. There's a fair chance they asked you something.

```faq
Q: What is CRM email sync?
A: A connection between your email account and your CRM. Emails with customers appear on their record automatically, matched by email address, so nobody has to copy or forward them.
Q: Can my boss read all my emails if I connect my inbox?
A: That depends on the sharing setting in your CRM. Many let you share only the date and participants, or keep certain addresses out completely. Check it before you connect.
Q: What's the difference between email sync and BCC?
A: With BCC you add a special address to each email you want saved, so it only works when you remember. Sync covers incoming and outgoing mail without you doing anything.
Q: Does CRM email sync work with Outlook?
A: Yes, most CRMs support Microsoft 365. An IT admin may need to approve the app once, and older Exchange servers and shared mailboxes aren't always supported.
Q: Will disconnecting my inbox delete the synced emails?
A: It varies by CRM. Some keep what's already there and some remove it. Look it up in the help pages before someone leaves the company, because that's when it matters.
```

```cta
Connect Gmail or Outlook, choose what's shared and see who's waiting on you. Try Omniscient free.
```
