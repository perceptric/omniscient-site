---
title: "Gmail Sending Limits: Daily Caps and Errors (2027)"
slug: gmail-sending-limits
target_keyword: "gmail sending limit"
meta_description: "Gmail lets you send to 500 people a day on a free account and 2,000 on paid Google Workspace. See every cap, what each error means and what to do about it."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Every Gmail sending cap in one table, what the error messages mean, and how to send to more people than the limit allows."
---

# Gmail Sending Limits: Daily Caps and Errors (2027)

If Gmail has just told you "You have reached a limit for sending mail", you can relax a little: the pause is temporary. Google says you can send again within 1 to 24 hours, and trying again sooner won't shorten the wait.

This guide lists every Gmail sending limit in one table and explains how Google counts. You'll also see how to find out who received an email that was cut off halfway, and which options you have when you need to reach more people.

**A free Gmail account can send to 500 recipients a day, and a paid Google Workspace account can send 2,000 emails a day. The day is a rolling 24 hours, so there's no reset at midnight. Every address counts, including Cc and Bcc. If you go over, you can send again within 1 to 24 hours.**

## All the limits in one table

| Limit | Free Gmail | Paid Google Workspace |
|---|---|---|
| Per day | 500 | 2,000 |
| During a Workspace trial | | 500 |
| People in one email | 500 | See below |
| Mail merge, per day | Not included | 1,500, on plans that have it |
| Sent through another email app (SMTP), per message | 100 | 100 |
| Sent through the Gmail API, per message | 500 | 500 |
| Emails waiting in Schedule send | 100 | 100 |

SMTP is the standard way other email apps send through your Gmail account, and the API is how software connects to it. A few of the limits need more explanation:

- **The day is a rolling window.** Google counts the last 24 hours. If you sent 400 emails at 4 PM yesterday, they still count at 3 PM today and stop counting after 4 PM, so waiting until midnight doesn't help.
- **The limit covers your whole account.** Your phone, your laptop, Outlook and any tool connected to your Gmail all draw on the same daily number.
- **Other email apps have a lower cap per message.** If you use Apple Mail or Outlook with your Gmail address, one message can go to up to 100 people, compared with 500 in Gmail itself.
- **Workspace has its own caps for a single message.** Google publishes them on its Workspace admin help pages, so check there before you send one email to a very large group.

## How Google counts recipients

It's easy to assume that one email counts as one. Google counts recipients, so an email to 50 people uses 50 of your daily number.

Say you import wine and have 620 customers on a list. You'd like to tell them all about a new shipment. Here's how five ways of doing that work out:

```graphic
kind: rows
# 620 customers, five ways to write to them
One email, all 620 in Bcc, free Gmail | [- Blocked] | Over 500 in a single email
620 separate emails, free Gmail | [- Stops at 500] | The other 120 have to wait until the next day
310 today and 310 tomorrow, free Gmail | [+ Fits] | Leaves 190 each day for normal mail
Mail merge, paid Workspace | [+ Fits] | Under 1,500, and everyone gets their own email
Mail merge with yourself in Bcc | [+ Fits] | Your 620 copies count too, for 1,240 in total
```

The last row is worth a closer look. In a mail merge, an address in Bcc gets a copy of every email, and each copy counts. With 800 customers, that single Bcc would bring the total to 1,600, which is over the mail merge limit.

It also helps to leave room for your ordinary work. If the announcement uses all 500, you can't reply that day to a customer who writes back to place an order.

## What the errors mean

| You see | What it means | What to do |
|---|---|---|
| "You have reached a limit for sending mail" | Too many recipients in one email, or too many emails in a day | Stop. Send again in 1 to 24 hours |
| "Messages you sent couldn't be delivered" | You wrote to a lot of addresses that don't exist | Clean the list. You may be able to send again after 24 hours |
| "The user you are trying to contact is receiving mail at a rate that prevents additional messages" | The recipient's mailbox is getting too much mail | Try later, or reach them another way |
| A reply from mailer-daemon | One email bounced | Open it. The reason is in the text |

![What to do when Gmail stops you: stop sending, find out who already got it, wait up to 24 hours, split the rest over several days](/assets/blog/gmail-sending-limits/stopped.svg "What to do when Gmail stops you")

Take the second error seriously, because it means Google saw many bad addresses at once. That's typical of bought lists. If your own list is just old, remove every address that bounced before you send again.

### How to see who received your email

If you were cut off partway through a set of separate emails, open **Sent**. Everything in that folder left your account. Then search for messages from mailer-daemon, because an email can appear in Sent and still have been returned.

If you sent one email with everyone in Bcc, there's only one message to look for in Sent.

Write down the last person who received it before you do anything else. That way, nobody gets the same message twice when you continue.

## How to send to more people

Start with the first option and move down the list as your needs grow.

```tree
# Which way of sending fits your list?
Who are you writing to?
  The same club or team each time: A Google Group
  Customers: How often do you write to all of them?
    Every month: A newsletter tool
    Now and then: Do you have a paid plan with mail merge?
      Yes: Gmail mail merge
      No: Separate emails over several days
```

### 1. Spread the emails over several days

Sending to 620 customers over three days comes to about 207 a day, which fits a free account. The replies arrive over three days too, so you have more time to answer them.

### 2. Use mail merge on a paid plan

Gmail's own mail merge sends each person a separate email, with their name in it and an unsubscribe link at the bottom. It comes with Workspace Individual, Business Standard, Business Plus and several Enterprise and Education plans. You can reach 1,500 people a day with it, and the last 500 of your 2,000 are kept free for normal mail.

### 3. Create a Google Group for people you write to often

If you always write to the same people, such as a club or a team, Google suggests creating a group. You then send to one address.

### 4. Choose a newsletter tool for regular mailings

If you write to all 620 customers every month, a newsletter tool is usually the best choice. It handles unsubscribes and design for you, and your own mailbox stays free for conversations.

It can be tempting to open three more free accounts and send 500 from each. Try to avoid that, because spammers do the same thing and your emails may be treated like theirs.

## Why it's better to stay below the limit

The daily cap only tells you when Google will stop you. Gmail also decides whether each email goes to the inbox or to spam, and it can do that long before you reach 2,000.

Google asks senders to increase volume slowly and to avoid bursts. An account that has sent 10 emails a day for a year and then sends 1,900 in one day stands out. For people who don't know you yet, a good rule is to stay at a few dozen a day from one mailbox.

If your sending grows, there's one more number to know: **5,000 a day to personal Gmail addresses.** From about that level, Google treats you as a bulk sender permanently, with stricter rules about authentication and one-click unsubscribe. A single Gmail mailbox can't reach it, so this only applies once you use a separate sending service.

## Sending from a CRM

A CRM keeps your customers, deals and conversations in one place, and many can send email through your own mailbox. Those emails count toward your Gmail limit. Before you choose one, ask whether it knows your daily limit and whether it leaves room for your normal mail.

[Omniscient](/product/outreach/) is an agentic CRM for B2B sales teams that sends outreach from your own Gmail or Google Workspace mailbox, one person at a time. You press Connect email and sign in with Google. From then on, each mailbox has its own daily limit for outreach, well below Google's caps:

| Mailbox | Omniscient's default per day | Google's cap |
|---|---|---|
| Free Gmail address | 50 emails | 500 recipients |
| Google Workspace | 100 emails | 2,000 emails |
| New mailbox | 20 emails, plus 10 more each day | Depends on the account |

![The Connect email window in Omniscient with a work address recognized as Google and a Continue with Google button](/assets/blog/product/connect-google.webp "Outreach goes out from the mailbox you connect here")

That leaves most of your allowance for normal mail. Say you wanted to write to the wine importer's 620 customers as personal sales emails. From one Workspace mailbox at 100 a day, the list would take seven sending days, because emails go out Monday to Friday between 9 and 5 in each person's time zone. If 3% of them bounce, the mailbox pauses so you can check the addresses.

You can add the whole list at once, and Omniscient holds the rest until the next day. Follow-ups stop for anyone who replies. Starter is $19 a month for the whole team with one connected inbox, and Growth is $69 with three.

It suits sales emails and follow-ups to people you'd like an answer from. It doesn't send bulk marketing email, so a monthly newsletter needs another tool. [HubSpot](/blog/hubspot-crm-review/) is a good option if you want marketing email and a CRM together.

## Conclusion

You can send to 500 recipients a day on free Gmail and 2,000 on paid Workspace, counted over the last 24 hours.

If you're over the limit now, check who already received your email and plan the rest over the next few days. Leave some room each day for replies, so you can answer the people who write back. We hope your next mailing goes out without interruption.

```faq
Q: How many emails can you send per day with Gmail?
A: You can send to 500 recipients on a free account and 2,000 on a paid Google Workspace account. During a Workspace trial, the limit is 500.
Q: When does the Gmail sending limit reset?
A: There's no fixed reset time. Google counts the last 24 hours, so your allowance comes back bit by bit, 24 hours after each email. If you've hit the limit, you can send again within 1 to 24 hours.
Q: Do Cc and Bcc count toward the Gmail limit?
A: Yes. Every recipient counts, so one email to 50 people in Bcc uses 50 of your daily number.
Q: Can you increase the Gmail sending limit?
A: Moving from a free account to a paid Google Workspace plan takes you from 500 to 2,000 a day. Beyond that, use a sending service or a newsletter tool.
Q: Will Google close your account if you hit the limit?
A: The usual result is a pause of up to 24 hours. Sending mail that people often report as spam is more serious, because it can affect how your future emails are delivered.
```

```cta
Send from your own mailbox at a safe daily pace, and keep every reply in one place.
```
