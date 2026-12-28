---
title: "How to A/B Test Cold Emails? Step-by-Step (2027)"
slug: cold-email-ab-testing
target_keyword: "cold email a/b testing"
meta_description: "A/B test cold emails on a small list: what to test first, how many emails each version needs, how to split fairly and how to tell a real win from plain luck."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to test two cold emails against each other with an honest number of people, and what to do when your list is too small."
---

# How to A/B Test Cold Emails? Step-by-Step (2027)

Here's an experiment that ruins a lot of other experiments. Take one cold email. Send it to 100 people. Then send exactly the same email to another 100.

You'd expect the same number of replies. But if about 5% of people normally reply, then four times out of ten one group will beat the other by three replies or more. Five against two, say. Same words, same sender, same day.

Now imagine you'd changed the subject line in between. You'd have a winner, a chart, and possibly a talk at a conference.

So most of A/B testing is simply not fooling yourself. The rest is easy.

**To A/B test a cold email, change one big thing, split a similar list at random, send both versions over the same days, and count replies from people who are interested. With a 5% reply rate, you need roughly 430 people per version to spot a doubling, so test big ideas and leave the small wording alone.**

## What's worth testing?

The size of the change decides everything. A small change makes a small difference, and a small difference needs an enormous list before you can see it.

| Test | Difference it could make | Worth it on a small list? |
|---|---|---|
| Who you write to | Huge | Yes, first |
| The problem you open with | Big | Yes |
| What you ask for at the end | Big | Yes |
| Long or short | Medium | Maybe |
| Subject line | Medium | Maybe |
| "Hi" or "Hello" | Tiny | No |
| The color of anything | None | It's an email |

Say you run a translation agency and want to work with companies that sell machines abroad. You could test "Quick question" against "A quick question". Or you could test an email about manuals that customs keeps sending back, against one about losing orders because the German website is in English.

The second test teaches you something about your customers whichever side wins. You can use that on your website, on calls and in the next hundred emails.

## Step 1: Write down what you believe

One sentence, before you start: "I think export managers care more about delayed shipments than about their website, so version A will get more interested replies."

It feels like school. But it does two things. It makes you test an idea, where otherwise you'd be testing two sentences. And it stops you from finding a story afterwards, because with enough columns in a spreadsheet something always looks interesting.

## Step 2: Change one thing

Version A and version B, same subject, same length, same question at the end. Only the problem is different.

```graphic
kind: cols
# One thing changes
col: Version A | [= Shipments]
+ Subject: your manuals in Polish
~ Hi Ewa, a machine can sit at the border for weeks because page 40 of the manual was never translated.
+ Who checks that at Brandt, you or the engineers?
col: Version B | [= Website]
+ Subject: your manuals in Polish
~ Hi Ewa, a buyer in Poland who opens your site gets the specs in German and a contact form in English.
+ Who looks after that at Brandt, you or marketing?
```

Look at the subject, though. It fits version A and it's plain wrong for version B. That's a very common way to break a test: B loses, and you'll never know if it was the idea or the subject. Something neutral, like "Brandt in Poland", is fair to both.

## Step 3: Work out how many people you need

This is the step everyone skips. The table shows how many people each version needs, if you want a good chance (80%) of noticing a real difference and only a small chance (5%) of being fooled by luck.

| Normal reply rate | Better version gets | People per version | In total |
|---|---|---|---|
| 5% | 6% | about 8,200 | 16,400 |
| 5% | 7.5% | about 1,500 | 3,000 |
| 5% | 10% | about 430 | 860 |
| 5% | 15% | about 140 | 280 |

![People needed per version when the normal reply rate is 5%: 8,200 to spot 6%, 1,500 to spot 7.5%, 430 to spot 10% and 140 to spot 15%](/assets/blog/cold-email-ab-testing/sample.svg "Small improvements need giant lists")

Read it from the bottom. With 280 people you can find out if an email is three times as good. With 860, twice as good. To notice a move from 5% to 6% you'd need more export managers than you're ever likely to meet.

If you send 50 emails a week, a fair test of a doubling takes 17 weeks or so. That's fine to know in advance, and a bit sad to find out in week 12.

## Step 4: Split the list fairly

Not the first half and the second half. Lists have an order: alphabetical, by city, by the date you found them, by how excited you were. The top half is usually better.

In a spreadsheet:

1. Add a column and type `=RAND()` in every row.
2. Copy it and paste it back as values, so the numbers stop moving.
3. Sort by that column.
4. The first half gets A, the rest get B.

And keep people from the same company in the same group. Two colleagues comparing two different emails from you is a conversation you don't want to be in.

## Step 5: Send them side by side

Same days, same hours, same mailbox. If A goes out on Tuesday and B on Friday afternoon, you've tested Friday afternoon.

Send a small daily number and alternate. If you're using two mailboxes, each should send half of each version, since one may have a better name with Gmail than the other.

Then leave it alone. Peeking is fine, and stopping early because B is ahead isn't. Leads swap around all the time in the first weeks.

## Step 6: Count the right thing

Opens are tempting, because there are so many of them. But some email apps load images by themselves, and that can look like an open. And nobody has ever paid an invoice with an open.

Count replies, and split them in three:

- **Interested:** a question, a yes, "send me more".
- **Not now or no:** polite, useful, not a sale.
- **Please go away.**

An annoying email can win on total replies. You want the first group.

## Step 7: Decide, and mean it

Say both versions went to 430 people, and it looks like this:

| | A: shipments | B: website |
|---|---|---|
| Sent | 430 | 430 |
| Interested | 39 | 20 |
| Not now or no | 14 | 17 |
| Please go away | 3 | 6 |

A got 9.1% interested, B got 4.7%. A gap that size would turn up by luck about once in a hundred tests, so I'd believe it.

Compare that with a test of 150 each that ends 9 to 6. It sounds convincing, "50% more replies", and luck does that more than half the time. The honest result is "we don't know".

You don't need to do the sums yourself. Search for a two-proportion or A/B test calculator, type in the four numbers, and look at the p-value. Under 0.05 is the usual line. An AI chat app can do it too, if you ask it to run the calculation and show its working.

Then act on it. Use A for everyone, write down what you learned about export managers, and pick the next question.

## What if your list is small?

Most are. If there are 200 companies in the world that could buy from you, please don't spend them on a significance test.

Do this instead:

- **Test on the phone.** Ten calls with export managers will tell you which problem hurts.
- **Read the replies.** Eight replies that say "it's really the certificates" are worth more than any percentage.
- **Go one after another.** Send 40, read what comes back, improve the email, send the next 40. You won't have proof. You'll have a better email.
- **Test the big thing only.** Two different types of company, or two different offers.

I'd say that's the right plan for most small teams, and nobody should feel bad for not having a p-value.

## Doing it in a tool

A spreadsheet and two saved templates work for a first test. Outreach tools can split the list for you.

Ours, [Omniscient](/product/outreach/), can run up to three versions of an email in a workflow on the Multichannel plan, and marks each reply as Interested, Not interested and so on, so you're counting the right thing without reading every "out of office". It won't make a small list bigger, though. With three versions you need the number from the table three times over.

![A list of people in Omniscient with name, email, title and company, ready to be split for a test](/assets/blog/product/people-list.webp "Split people at random, and keep colleagues in one group")

If you send hundreds of thousands of marketing emails, use an email marketing tool. At that size even "Hi" against "Hello" gets an answer.

## Conclusion

Test big things, split at random, count interested replies and wait until you've got enough of them. And when the result is "we don't know", write that down too.

Before your first test, try the experiment from the top: same email, two groups. It costs nothing, and you'll look at every "winning subject line" differently afterwards.

```faq
Q: How many emails do I need for a cold email A/B test?
A: It depends on the difference you hope to see. With a 5% reply rate, about 430 people per version to notice a jump to 10%, and about 8,200 per version to notice a move to 6%.
Q: What should I A/B test first in a cold email?
A: Who you write to, then the problem you open with, then what you ask for. They make the biggest difference, so they show up on smaller lists.
Q: How long should a cold email A/B test run?
A: Until both versions have gone to the number of people you planned, plus about two weeks for slow replies. Decide the number before you start.
Q: Should I measure open rate or reply rate?
A: Replies, and best of all interested replies. Opens are unreliable because some email apps load images automatically.
Q: Can I test more than two versions at once?
A: Yes, but each version needs its own full group of people. With a small list, two is plenty.
```

```cta
Try two versions of your email and see which one people reply to.
```
