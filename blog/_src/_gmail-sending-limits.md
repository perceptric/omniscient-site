---
title: "Gmail Sending Limits: Daily Caps and Errors (2027)"
slug: gmail-sending-limits
target_keyword: "gmail sending limit"
meta_description: "Gmail lets you send to 500 people a day on a free account and 2,000 on paid Google Workspace. See every cap, what each error means and what to do about it."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Every Gmail sending cap in one table, what the error messages mean, and how to send to more people than the limit allows."
---

# Gmail Sending Limits: Daily Caps and Errors (2027)

"You have reached a limit for sending mail."

It usually appears at the worst possible moment, since the worst possible moment is when you're sending a lot of email. The invitations are half out. You don't know which half.

First, the thing you want to know: **you're not in trouble, and it goes away by itself.** Google says you can send again within 1 to 24 hours. Trying again every five minutes won't speed it up.

Now let's look at what you ran into, and how to not do it next time.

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

A few of these need a word.

**The day rolls.** Google counts the last 24 hours. If you sent 400 emails at 4 PM yesterday, they still count at 3 PM today and they're gone by 5. Waiting until midnight does nothing.

**It's for your whole account.** Your phone, your laptop, Outlook and any tool connected to your Gmail all take from the same number.

**The 100 surprises people.** If you use Apple Mail or Outlook with your Gmail address, one message can go to up to 100 people, even though it's 500 in Gmail itself.

**People in one email, on Workspace.** Google publishes the numbers for one single message on its Workspace admin help pages. Look them up there before you put half a city in Bcc.

## How the counting works

This is where people go wrong. Google counts recipients, and one email can have a lot of them.

Say you import wine and have 620 customers on a list. A new shipment of Barolo arrives, and you want to tell them all.

```graphic
kind: rows
# 620 customers, five ways to write to them
One email, all 620 in Bcc, free Gmail | [- Blocked] | Over 500 in a single email
620 separate emails, free Gmail | [- Stops at 500] | The other 120 get theirs tomorrow
310 today and 310 tomorrow, free Gmail | [+ Fits] | With 190 left each day for normal mail
Mail merge, paid Workspace | [+ Fits] | Under 1,500, and everyone gets their own email
Mail merge with yourself in Bcc | [+ Fits, just] | You get 620 copies. That's 1,240
```

Look at the last row. In a mail merge, a Bcc address gets a copy of every single email, and each copy counts. With 800 customers, that one Bcc would make it 1,600, and it would no longer fit.

And don't forget your ordinary work. If the shipment email uses all 500, you can't answer the first customer who writes back to order a case. That's a very annoying way to sell nothing.

## What the errors mean

| You see | What it means | What to do |
|---|---|---|
| "You have reached a limit for sending mail" | Too many recipients in one email, or too many emails in a day | Stop. Send again in 1 to 24 hours |
| "Messages you sent couldn't be delivered" | You wrote to a lot of addresses that don't exist | Clean the list. You may be able to send again after 24 hours |
| "The user you are trying to contact is receiving mail at a rate that prevents additional messages" | It's their mailbox that's flooded, not yours | Try later, or reach them another way |
| A reply from mailer-daemon | One email bounced | Open it. The reason is in the text |

![What to do when Gmail stops you: stop sending, wait up to 24 hours, find out who already got it, split the rest over several days](/assets/blog/gmail-sending-limits/stopped.svg "What to do when Gmail stops you")

The second one deserves some respect. It means Google saw many bad addresses at once, which is what a bought list looks like from the outside. If yours is just old, take out everyone who bounced before you try again.

### You were cut off halfway. Who got it?

If you sent separate emails, look in **Sent**. What's there went out. Then look for bounces, which come from mailer-daemon, because an email can be in Sent and still have been returned.

If it was one big email with everyone in Bcc, it either went or it didn't.

Write down the last name that worked before you do anything else. People who get the same invitation twice will tell you about it.

## How to send to more people

In the order I'd try them:

**1. Spread it out.** 620 customers over three days is about 207 a day. Nobody on that list knows or cares that somebody else heard about the Barolo on Tuesday. As a bonus, the replies are spread out too, and you can answer them.

**2. Use mail merge on a paid plan.** Gmail's own mail merge sends each person a separate email, with their name in it and an unsubscribe link at the bottom. It comes with Workspace Individual, Business Standard, Business Plus and several Enterprise and Education plans. You can reach 1,500 people a day with it, and the last 500 of your 2,000 are kept free for normal mail.

**3. Use a Google Group for a group.** If it's always the same people, such as a club or a team, Google itself suggests creating a group. You write to one address.

**4. Use a newsletter tool for a newsletter.** If you write to all 620 every month, this is the right answer. You get a proper design, unsubscribes are handled and your own mailbox stays out of it.

What I wouldn't do is open three more free accounts and send 500 from each. It looks exactly like what spammers do, because it's what spammers do.

## The limit isn't a target

You can send 2,000 emails a day with Workspace. That doesn't mean it's wise.

The cap says when Google stops you. Long before that, Gmail is deciding whether your emails belong in the inbox or in spam, and there the questions are different ones. Do people open them and answer? Do they mark them as spam? Did you send 10 a day for a year and then 1,900 on a Tuesday?

Google asks senders to increase volume slowly and to avoid bursts. For people who don't know you yet, I'd stay at a few dozen a day from one mailbox, whatever the limit says.

There's one more number to know about, in case you grow: **5,000 a day to personal Gmail addresses.** From about there, Google treats you as a bulk sender, for good, with stricter rules about authentication and one-click unsubscribe. You'll only get there with a separate sending service, since no single Gmail mailbox can.

## If you send from a CRM

Emails sent through your own mailbox count toward your own limit, whatever tool presses the button. Ask any tool two things: does it know my daily limit, and does it leave room for my normal email?

In [Omniscient](/product/outreach/), our CRM, each mailbox has its own daily limit, new mailboxes start slowly, and sending pauses if too many emails bounce. It's meant for sales emails and follow-ups to people you want an answer from. For the monthly Barolo newsletter, please use a newsletter tool. [HubSpot](/blog/hubspot-crm-review/) has marketing email and a CRM in one place, if you'd like both.

## Conclusion

500 a day on free Gmail, 2,000 on paid Workspace, counted over the last 24 hours, and every recipient counts.

If you're over it right now, close the laptop. Work out who got the email, split the rest over the next few days, and leave yourself room to answer the ones who say yes.

```faq
Q: How many emails can I send per day with Gmail?
A: 500 on a free account and 2,000 on a paid Google Workspace account. During a Workspace trial it's 500.
Q: When does the Gmail sending limit reset?
A: It rolls. Google counts the last 24 hours, so your allowance comes back bit by bit, 24 hours after each email. If you've hit the limit, you can send again within 1 to 24 hours.
Q: Do Cc and Bcc count toward the Gmail limit?
A: Yes. Every recipient counts. One email to 50 people in Bcc uses 50 of your daily number.
Q: Can I increase my Gmail sending limit?
A: Moving from a free account to a paid Google Workspace plan takes you from 500 to 2,000 a day. Beyond that, use a sending service or a newsletter tool.
Q: Will Google close my account if I hit the limit?
A: The usual result is a pause of up to 24 hours. Repeatedly sending mail people report as spam is a different matter, and it can hurt how your mail is delivered.
```

```cta
Send from your own mailbox at a safe daily pace, and keep every reply in one place.
```
