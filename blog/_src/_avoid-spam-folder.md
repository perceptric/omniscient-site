---
title: "How to Keep Emails Out of Spam? (2027)"
slug: avoid-spam-folder
target_keyword: "avoid spam"
meta_description: "Emails landing in spam? Run a two-minute check on your own message, fix SPF, DKIM and DMARC, clean up your list and habits, and get out of spam step by step."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to find out why your emails go to spam, fix the technical part once, and keep the habits that hold you in the inbox."
---

# How to Keep Emails Out of Spam? (2027)

When your emails go to spam, there's usually a cause you can find and fix. This guide starts with a two-minute check of your own email. It then takes you through the five fixes that matter most, and shows you how to recover if you're already in the spam folder.

Many people begin by removing words such as "free" from their emails. That rarely solves the problem, because spam filters look mainly at two other things: **whether they can confirm who sent the email, and whether people want to receive it.**

**To keep emails out of spam, set up SPF, DKIM and DMARC on your domain so mailboxes can verify you, write only to people who expect to hear from you, remove addresses that bounce, and raise your sending volume slowly. Google wants fewer than 1 in 1,000 of your emails reported as spam, and asks you never to reach 3 in 1,000.**

## Start with a two-minute check

First, find out whether mailboxes can verify you. Send a normal email from your work address to a personal Gmail address. Then, on a computer:

1. Open the email in Gmail.
2. Click the small arrow under the sender's name.
3. Look for **Mailed by** and **Signed by**, with your own domain next to them.
4. For more detail, click the three dots next to Reply, then **Show original**. Look for "spf=pass" and "dkim=pass".

If there's a question mark next to your name, or one of those doesn't say pass, begin with Fix 1. The other steps help less until Gmail can confirm that the email is from you.

If your email landed in Spam, open it there. Gmail explains the reason in a line at the top.

Your result tells you which fix to start with:

```tree
# Which fix should you start with?
Do SPF and DKIM both pass?
  No: Fix 1: verify your domain
  Yes: Which emails go to spam?
    Only those from another tool: Fix 1: allow that service
    Large mailings: Do many of them bounce?
      Yes: Fix 3: clean your list
      No: Fix 2: check who expects it | Then slow down with Fix 4
    One particular email: Fix 5: check the email itself
```

## Fix 1: Set up SPF, DKIM and DMARC

Anyone can put your address in the "From" field of an email. Three records on your domain let mailboxes tell your real emails from fake ones.

| Record | What it does | Example in plain words |
|---|---|---|
| SPF | Lists the services that may send for your domain | "Our mail comes from Google and from our invoice program" |
| DKIM | Adds a signature to every email | "This email is from us, and nobody changed it on the way" |
| DMARC | Says what to do when the other two fail | "If the check fails, here's how we'd like you to handle the email" |

Google asks for SPF or DKIM from everybody who writes to personal Gmail addresses, and for all three from anyone sending more than 5,000 emails a day. Microsoft asks for the same three from senders of that size to Outlook.com and Hotmail. It's worth setting up all three at any size, because you only need to do it once.

You add the records where your domain is managed, which is usually the company you bought it from. Your email provider has a page with the exact text to paste. If you've never opened those settings, the person who built your website can probably help.

**Remember every service that sends for you.** Your email may come from Google, while invoices come from your accounting program, reminders from a booking tool and newsletters from somewhere else. Each one needs to be allowed. If your normal emails arrive and your invoices don't, check the invoice program first.

## Fix 2: Write to people who expect it

Filters watch how people react to your emails. Opens and replies help you, and each click on "Report spam" counts against you.

Google asks senders to stay under 0.1% and never to reach 0.3%. Here's what that means for every 1,000 emails:

![How many spam reports are too many, out of 1,000 emails: below 1 is where Google wants you, and 3 is the line it says never to reach](/assets/blog/avoid-spam-folder/reports.svg "Google's limits for spam reports, per 1,000 emails")

Say you run an accounting firm and email your 380 clients about a tax deadline. One spam report is 0.26%, and two are 0.53%. A single email to a small list doesn't decide your reputation, but it shows how few reports it takes to pass the limit.

These habits keep reports low:

- **Build your own list.** Google advises against buying lists, because the people on them never asked to hear from you.
- **Make it easy to unsubscribe.** In newsletters and other bulk emails, put the link where people can see it. Someone who can't find it may report the email as spam to make it stop.
- **Act on the first request.** When someone asks you to stop, remove them right away.
- **Use the same name and address every time.** A sender such as "Hanne at Bergmann Accounting" is easier to recognize than "noreply".

## Fix 3: Remove addresses that bounce

Addresses stop working when people change jobs or companies close, and some were typed wrong from the start. If you write to many addresses that don't exist, your list looks like a bought one to the filter.

After each email to a large group, go through the bounces and remove those addresses. If you haven't written to a list for over a year, start with the people you know are active.

A good rule of thumb is to stop when more than 3 in 100 emails bounce, and to clean the list before you continue.

## Fix 4: Increase your volume slowly

Say your mailbox has sent about 20 emails a day for two years, and one morning it sends 380. The filter can't tell a tax deadline from a hacked account, so it may treat the change as a risk.

Google's advice is to increase slowly, keep a steady pace and avoid bursts. For the 380 deadline emails, you could send 95 a day over four days:

| Day | Who | Emails |
|---|---|---|
| Monday | Clients you've emailed this month | 95 |
| Tuesday | Clients from this quarter | 95 |
| Wednesday | The rest, A to M | 95 |
| Thursday | The rest, N to Z | 95 |

It helps to start with the people most likely to answer, because their replies show the filter that your emails are wanted. Spreading the emails out also gives you a steadier flow of questions to handle.

## Fix 5: Check the email itself

Single words rarely send an email to spam, but the way it's put together can raise suspicion. Compare these two versions of the same reminder:

```graphic
kind: cols
# The same reminder, written two ways
col: Looks like spam | [- Risky]
- From: noreply@mail-bergmann-info.com
- Subject: RE: URGENT ACTION REQUIRED
- One big picture with all the text in it
- "Click here", going to a shortened link
col: Easy to trust | [+ Fine]
+ From: Hanne at Bergmann Accounting
+ Subject: Your tax papers by April 1
+ Three sentences you can read
+ A link that says where it goes
```

Google's guidelines cover several of these points. They ask you to avoid a fake "Re:", misleading subject lines or sender names, and hidden text. They also ask for links that tell people what to expect.

## How to get out of the spam folder

If your emails already go to spam, these steps can bring you back to the inbox. It usually takes some time, so it helps to start soon.

1. **Run the two-minute check** and fix whatever fails.
2. **Pause your large mailings** for a week or two. Keep writing normal emails, one at a time.
3. **Ask a few clients for help.** If they open Spam, select your email and click **Not spam**, Gmail will deliver your next ones to their inbox. Adding you to their contacts does the same.
4. **Look at your numbers.** Google's Postmaster Tools is free and shows your spam rate and errors for personal Gmail addresses. If you send only a few emails, it may have little to show.
5. **Start again with a small group,** beginning with the people who usually answer.

For step 3, contact people by text or phone, since your emails may not reach them. You could write:

> Hi Tom, Hanne here. I've sent you the list for your tax papers, and I think Gmail put it in Spam. Could you look there, and click "Not spam" if you find it? Then the next one will come through.

## What usually doesn't help

- **Lists of forbidden words.** Plenty of normal emails contain "free" and reach the inbox. Your time is better spent on the checks above.
- **A new domain.** A new domain has no sending history, so it has to earn trust from the beginning. The old problem can also return if your habits stay the same.
- **Sending the same email again.** Until you've fixed the cause, the second copy is likely to go to spam as well.
- **Paying for a promise of 100% inbox delivery.** The mailbox provider, such as Google or Microsoft, decides where each email goes, so nobody else can guarantee it.

## Tools that can help

A small office can do all of this by hand: set up the records once, then check bounces after each large mailing.

If you send sales emails regularly, software can take over some of the checks. [Omniscient](/product/outreach/) is an agentic CRM for B2B teams. It checks SPF, DKIM and DMARC on your sending domain, grades addresses before you write to them, starts new mailboxes slowly, and pauses when bounces go up. Choosing the right people and writing something useful is still your part, and those two things affect spam reports the most.

Omniscient doesn't send bulk marketing email. For newsletters, use a newsletter tool and connect it to your domain, so the emails are signed as you.

## Conclusion

Set up the three records, write to people who expect to hear from you, remove addresses that bounce and keep your volume steady. Together, those habits do far more than changing a few words.

Try the two-minute check today. If SPF and DKIM both pass, the main technical part is working, and you can turn to your list and your sending pace. We hope your next email lands right where it should.

```faq
Q: Why are your emails going to spam?
A: The most common reasons are that the mailbox can't verify your domain (SPF, DKIM or DMARC is missing), that people have reported your emails, or that you suddenly sent many more than usual. Start with the check in Gmail under Show original.
Q: How do you stop emails from going to spam in Gmail?
A: Set up SPF, DKIM and DMARC, keep spam reports below 0.1%, remove addresses that bounce and raise your volume slowly. Ask people who find you in Spam to click "Not spam".
Q: Do words like "free" send emails to spam?
A: Rarely on their own. Whether you're verified and whether people want your email matter far more. A misleading subject line is a real problem, though, and Google's guidelines warn against it.
Q: How long does it take to get out of spam?
A: Fixing the records can help quickly. Repairing a poor reputation takes longer, often a few weeks of small, steady sending to people who reply.
Q: What spam rate is too high?
A: Google asks senders to stay below 0.1% and never to reach 0.3%. That's 1 and 3 reports for every 1,000 emails to personal Gmail addresses.
```

```cta
Send from your own mailbox with the technical checks done for you, and see every reply.
```
