---
title: "What Is Data Decay? Causes and How to Prevent It"
slug: what-is-data-decay
target_keyword: "data decay"
meta_description: "Data decay is what happens when customer information slowly goes out of date. See why it happens, how to measure yours in an hour and seven ways to slow it."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Why accurate contact lists go out of date, how to measure it in your own CRM in an hour, and seven ways to slow it down."
---

# What Is Data Decay? Causes and How to Prevent It

A contact list can be accurate when you build it and unreliable two years later, even if nobody has edited it. People change jobs, companies merge, and phone numbers pass to someone else.

This guide explains why that happens and what it costs. You'll also learn how to measure decay in your own CRM in about an hour, and which habits slow it down the most.

**Data decay is the gradual loss of accuracy in stored information as the real world changes.** In a CRM, it means contacts that were right when you saved them and no longer are, because someone changed jobs, a company moved or a number was reassigned.

## How fast does data decay?

One widely quoted figure comes from [HubSpot](https://www.hubspot.com/database-decay). It says email marketing databases degrade by about 22.5% a year, based on MarketingSherpa research that found 2.1% a month. That research is older, and your industry may be faster or slower, so treat it as a rough guide.

Here's what 2.1% a month would do to a list of 1,000 contacts that nobody updates:

```graphic
kind: rows
# 1,000 contacts with no updates
Today | [+ 1,000 right] | Every record has just been checked
After 6 months | [~ About 880] | Roughly one in eight is out of date
After 1 year | [~ About 775] | More than one in five is out of date
After 2 years | [- About 601] | Four in ten are out of date
```

Outdated records are hard to spot because they look the same as accurate ones. Teams often find out only when an email bounces or a stranger answers the phone.

## What causes data decay?

Much of it comes from ordinary changes at the companies you sell to:

| What changes | What it does to your records |
|---|---|
| A person changes jobs | Email, phone and title all go out of date at once |
| Someone gets promoted | Your message is written for their old role |
| A company moves | The address, and sometimes the sales territory, is wrong |
| Companies merge or rename | You may hold two records for one company |
| A company closes | Calls and emails go nowhere |
| A person's name changes | Greetings and email addresses no longer match |

The way a team works can make it worse:

- **Typing mistakes.** An address saved as "gmial.com" was never going to work, and it's easy to miss.
- **Duplicates.** One record gets updated and the other doesn't, so the answer depends on which one you open.
- **Different spellings.** "St. Mary's", "Saint Marys" and "SMH" can end up as three separate companies.
- **Updates that stay in the inbox.** An autoreply may tell you that a contact is leaving and who's taking over. If nobody copies that into the CRM, the record stays wrong.

The last one is worth fixing first, because the correct information has already reached you.

## What data decay costs

**Selling time.** Say a salesperson calls 40 people a day, and each wrong number takes 3 minutes to dial, wait and look up again. If one in five numbers is wrong, that's 8 calls and 24 minutes a day. Over 220 working days it adds up to 88 hours, which is more than two working weeks.

**Email delivery.** When many of your emails bounce, mail providers trust your address less. Messages to people whose details are correct can then land in spam as well.

**Planning.** If a fifth of your 1,000 contacts can't be reached, a sales plan based on all 1,000 starts out too high.

## How to check your data in an hour

You don't need to review the whole database. A random sample gives you a good estimate:

```steps
1. Pick 50 contacts at random: Avoid choosing people you know, because their records are likely to be better than average.
2. Look each one up: Use LinkedIn or the company's website to see whether they still work there in the same role.
3. Compare the details: Check that the email address and company name still make sense.
4. Mark each record: Use right, wrong or unsure, and note which detail was wrong.
5. Work out the share: If 11 of 50 are wrong, that's 22%, or about 220 in a list of 1,000.
```

Next, group the wrong records by cause. If job changes explain most of them, you know which detail to watch first.

Write down the date and repeat the check in six months. The difference between the two results tells you how fast your own data changes, which is more useful for planning than an industry average.

## 7 ways to slow data decay

### 1. Start with your most important contacts

Check open deals and your best customers first, since a wrong detail there can cost you a sale. Contacts you met once several years ago can wait.

### 2. Act on bounces and autoreplies the same day

A bounced email tells you that a record needs attention. An autoreply about someone leaving usually means two updates: one for the person who left and one for whoever is taking over. It's also a natural reason to write to both of them.

### 3. Confirm details during calls

Ask "Is this still the best number for you?" at the end of a call. It takes a few seconds, and the answer comes from the most reliable source you have.

### 4. Merge duplicates

When one person has two records, updates get split between them. Merge the ones you have, and search by email before you add anyone new.

### 5. Use fixed lists for common fields

Offer a dropdown for fields such as country, industry and status. That prevents spelling differences, and it makes your filters and reports more reliable.

### 6. Record when each contact was last checked

A note such as "Checked on January 14" shows your team how far to trust a record. It also lets you sort for the oldest ones when you have time to review a few.

### 7. Use software that watches for changes

Checking a few hundred contacts by hand twice a year is a lot of work, and it's often the first task to slip in a busy month. Beyond that size, a tool that looks contacts up again and flags changes is usually worth paying for.

[Omniscient](/product/clean-data/) is an agentic CRM for B2B teams, and several of these seven jobs can be done in it:

- **Job changes:** The people you've saved are checked once a month, and you see [when someone moves to a new company or title](/product/prospecting/). On LinkedIn, the Chrome extension compares the profile with your record while you're looking at it.
- **Bounces:** Each email address has a grade for how safe it is to send to. You can filter for the lowest grade and fix those first.
- **Duplicates:** You open one record, search for the other by name or domain, and press Merge. Both histories end up on the one you keep. A merge can't be undone, so check that it's the same person first.
- **The date of the last check:** Add a date field called "Last checked" and sort by it, oldest first. After a review, tick the contacts you looked at and set the date for all of them together.

Say the record for a contact at Pallet Cloud still says Sales Director. When you open her profile, the panel shows that her title is now VP Sales, and "Update from LinkedIn" changes the record.

![A LinkedIn profile next to the Omniscient side panel, with a notice that the title changed from Sales Director to VP Sales and an Update from LinkedIn button](/assets/blog/product/extension-changed.webp "The panel shows the old and the new title, and one click updates the record")

![The Merge into Lumen Health window in Omniscient, with a field to search for the duplicate by name or domain](/assets/blog/product/merge-duplicate.webp "The duplicate's history moves to the record you keep, and the values you set there stay")

Synced emails help with the rest. An autoreply that says someone has left is filed under that person, so you can find it when you need the name of whoever took over. The extension, the merge tool and custom fields are on the free plan, and email sync starts at $19 a month for the team. If you're happy with your current CRM, look for a data enrichment tool that connects to it instead of switching.

## Use job changes as a reason to get in touch

When a contact changes jobs, you have a record to fix and often a new sales opportunity. They already know your company, and they may have a say in what their new employer buys. A short, friendly note is enough to start:

> "Hi Julia, my email to you bounced, so I looked you up. Congratulations on the new job. How's it going so far?"

Remember to find out who took over the old role too, so you don't lose touch with your existing customer.

## Data decay vs dirty data

**Dirty data** is any data that's wrong for any reason, including mistakes made on the day it was entered. **Data decay** is narrower. It describes data that was correct once and has since gone out of date.

You can prevent a lot of dirty data with careful entry and fixed lists. Decay will happen whatever you do, so it needs regular checks.

## Conclusion

Every contact list loses accuracy over time, and a regular check keeps the problem small. Start with a sample of 50 contacts to learn how much of yours is out of date, then fix the records behind your open deals and best customers.

For a quick first win, search your inbox for "no longer with the company". Each result shows you a record to update, and perhaps a former customer who'd be glad to hear from you.

```faq
Q: What is data decay?
A: It's the gradual loss of accuracy in stored information over time. In a CRM, contacts go out of date as people change jobs, companies move and phone numbers change.
Q: How fast does B2B data decay?
A: A commonly quoted figure is about 22.5% a year, from older MarketingSherpa research cited by HubSpot. Your own rate can differ, so check 50 random contacts every six months.
Q: What causes data decay?
A: People changing jobs or titles, companies moving, merging or closing, and changes to email addresses and phone numbers. Typing mistakes and duplicates make it worse.
Q: How do you prevent data decay?
A: You can't stop it, but you can slow it down by acting on bounced emails, confirming details on calls, merging duplicates, dating your checks and using tools that look for changes.
Q: What is the difference between data decay and dirty data?
A: Decayed data was correct once and went out of date. Dirty data is any incorrect data, including mistakes made when it was entered.
```

```cta
See when a contact changes jobs, and merge the duplicates in one place. Try Omniscient free.
```
