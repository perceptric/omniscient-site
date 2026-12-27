---
title: "How to Keep Emails Out of Spam? (2027)"
slug: avoid-spam-folder
target_keyword: "avoid spam"
meta_description: "Emails landing in spam? Run a two-minute check on your own message, fix SPF, DKIM and DMARC, clean up your list and habits, and get out of spam step by step."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to find out why your emails go to spam, fix the technical part once, and keep the habits that hold you in the inbox."
---

# How to Keep Emails Out of Spam? (2027)

"Did you get my email?"

"No, I don't think so... oh. It's in spam."

There's a particular silence after that sentence. You're a small accounting firm, the email was a reminder about a tax deadline, and Gmail filed it between a lottery win and some pills.

People usually react by looking at the words. They take out "free", they remove an exclamation mark, they wonder if "deadline" is dangerous. It's almost never the words. Spam filters mostly care about two other things: **can they tell it's really you, and do people want your email?**

**To keep emails out of spam, set up SPF, DKIM and DMARC on your domain so mailboxes can verify you, write only to people who expect to hear from you, remove addresses that bounce, and raise your sending volume slowly. Google wants fewer than 1 in 1,000 of your emails reported as spam, and trouble starts at 3 in 1,000.**

## Start with a two-minute check

Before you change anything, find out if mailboxes can tell who you are. Send a normal email from your work address to a personal Gmail address. Then, on a computer:

1. Open the email in Gmail.
2. Click the small arrow under the sender's name.
3. Look for **Mailed by** and **Signed by**, with your own domain next to them.
4. For more detail, click the three dots next to Reply, then **Show original**. Look for "spf=pass" and "dkim=pass".

If there's a question mark next to your name, or one of those doesn't say pass, you've found something. Fix that first. Everything further down helps less until it's done.

And if the email landed in Spam, open it there. Gmail puts a line at the top saying why.

## Fix 1: Prove that it's you

Anyone can type your address in the "From" field. It's a bit like writing somebody else's name on the back of an envelope. Three records on your domain sort it out.

| Record | What it says | In plain words |
|---|---|---|
| SPF | Which services may send for your domain | "Our mail comes from Google and from our invoice program" |
| DKIM | A signature on every email | "This one's from us, and nobody changed it on the way" |
| DMARC | What to do when the other two fail | "If it doesn't check out, here's what we'd like you to do" |

Google asks for SPF or DKIM from everybody who writes to personal Gmail addresses, and for all three from anyone sending more than 5,000 a day. Microsoft asks for the same three from senders of that size to Outlook.com and Hotmail. I'd set up all three at any size. You do it once.

You add them where your domain is managed, which is usually the company you bought it from. Your email provider has a page with the exact text to paste. If you've never opened those settings, ask whoever made your website. It's a small job.

**The part people miss is the other senders.** Your email comes from Google, but your invoices come from the accounting program, the reminders from the booking tool and the newsletter from somewhere else. Each has to be allowed. If your normal emails arrive and your invoices don't, that's where I'd look.

## Fix 2: Write to people who expect it

The filter watches what people do. If they open and answer, good. If they click "Report spam", bad, and it takes very few of them.

Google asks senders to stay under 0.1% and never to reach 0.3%. In real numbers:

![How many spam reports are too many, out of 1,000 emails: below 1 is where Google wants you, and 3 is where the trouble starts](/assets/blog/avoid-spam-folder/reports.svg "It takes very few people")

Say the firm emails its 380 clients about the deadline. One annoyed person is 0.26%. Two are 0.53%. A single email to a list this small can't tell you much, but it shows how little room there is.

So:

- **Don't buy lists.** Google says so directly, and it's right. Nobody on it asked for you.
- **Make stopping easy.** For anything like a newsletter, put an unsubscribe link where people can see it. Somebody who can't find it will find the spam button.
- **Stop when they say so.** The first time.
- **Look like yourself.** Same name and same address, every time. "Hanne at Bergmann Accounting" beats "noreply".

If your emails are read, answered and looked for, you'll survive the word "free".

## Fix 3: Clear out the dead addresses

Clients change jobs, companies close, somebody wrote "gmial.com" on a form in 2022. Writing to a lot of addresses that don't exist makes you look like someone who bought a list, because that's what a bought list does.

Every time you send to many people, go through the bounces and remove them. It takes ten minutes. If you haven't written to a list for over a year, start with the people you know are active.

My own rule of thumb is to stop when more than 3 in 100 bounce, and to clean the list before going on.

## Fix 4: No sudden moves

A mailbox that sends 20 emails a day for two years and then 380 before lunch has done something odd. Perhaps it's a tax deadline. Perhaps it's been hacked. The filter can't know.

Google's advice is to increase slowly, keep a steady pace and avoid bursts. For the deadline email, four days at 95 would do nicely:

| Day | Who | Emails |
|---|---|---|
| Monday | Clients you've emailed this month | 95 |
| Tuesday | Clients from this quarter | 95 |
| Wednesday | The rest, A to M | 95 |
| Thursday | The rest, N to Z | 95 |

Start with the people most likely to answer. Their replies are the best thing that can happen to your sender name.

It also means that the phone rings 20 times a day and not 80 times on Monday.

## Fix 5: Look at the email itself

I said it's almost never the words, and I'll stand by that. But an email can still look suspicious:

```graphic
kind: cols
# The same reminder, written two ways
col: Looks like spam | [- Risky]
- From: noreply@mail-bergmann-info.com
- Subject: RE: URGENT ACTION REQUIRED
- One big picture with all the text in it
- "Click here", going to a shortened link
col: Looks like Hanne | [+ Fine]
+ From: Hanne at Bergmann Accounting
+ Subject: Your tax papers by April 1
+ Three sentences you can read
+ A link that says where it goes
```

Google's guidelines have a few of these in writing: no fake "Re:", no misleading subject lines or sender names, no hidden text, and links where people know what to expect. If your email would make your aunt suspicious, it'll make the filter suspicious.

## Already in spam? How to get out

It takes a while, so start today.

1. **Do the check at the top** and fix whatever fails.
2. **Stop the big emails** for a week or two. Keep writing normal ones, one at a time.
3. **Ask a few clients for help.** If they open Spam, select your email and click **Not spam**, Gmail will deliver your next ones to their inbox. Adding you to their contacts does the same.
4. **Look at your numbers.** Google's Postmaster Tools is free and shows your spam rate and errors for personal Gmail addresses. If you send only a few emails, it may have little to show.
5. **Start again small**, with the people who answer.

Here's something you can send to clients for number 3. By text or on the phone, obviously:

> Hi Tom, Hanne here. I've sent you the list for your tax papers, and I think Gmail put it in Spam. Could you look there, and click "Not spam" if you find it? Then the next one will come through.

## What doesn't help

- **Lists of forbidden words.** They're a relic. You'll find "free" in plenty of the normal emails you get.
- **A new domain.** It's tempting to start fresh. But a new domain has no history at all, and strangers get watched more closely. If the habits are the same, you'll be back here in a month.
- **Sending it again.** If it went to spam on Monday, the same email on Tuesday will find its friend.
- **Paying someone who promises 100% inbox.** Nobody can promise that. The mailbox belongs to Google or Microsoft, and they decide.

## Help from your tools

A small office can do all of this by hand. Once, for the records, and then a bit of discipline.

If you send sales emails regularly, it's handy when the tool keeps an eye on it. [Omniscient](/product/outreach/), our CRM, checks SPF, DKIM and DMARC on your sending domain, grades addresses before you write to them, starts new mailboxes slowly, and pauses when bounces go up. It can't make people want your email, though. That bit's still yours.

For newsletters, use a newsletter tool and connect it to your domain, so the emails are signed as you.

## Conclusion

Prove it's you, write to people who expect it, clear out the dead addresses and don't make sudden moves. The words come last.

Do the two-minute check now. If both say pass, you can stop worrying about the technical part, and go and find out who's been getting reminders they never asked for.

```faq
Q: Why are my emails going to spam?
A: Most often because the mailbox can't verify your domain (SPF, DKIM or DMARC is missing), because people have reported your emails, or because you suddenly sent many more than usual. Start with the check in Gmail under Show original.
Q: How do I stop my emails from going to spam in Gmail?
A: Set up SPF, DKIM and DMARC, keep spam reports below 0.1%, remove addresses that bounce and raise your volume slowly. Ask people who find you in Spam to click "Not spam".
Q: Do words like "free" send emails to spam?
A: Rarely on their own. Being verified and being wanted matter far more. A misleading subject line, on the other hand, is a real problem.
Q: How long does it take to get out of spam?
A: Fixing the records can help quickly. Repairing a poor reputation takes longer, often a few weeks of small, steady sending to people who reply.
Q: What spam rate is too high?
A: Google asks senders to stay below 0.1% and never to reach 0.3%. That's 1 and 3 reports for every 1,000 emails to personal Gmail addresses.
```

```cta
Send from your own mailbox with the technical checks done for you, and see every reply.
```
