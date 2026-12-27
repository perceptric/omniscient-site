---
title: "How to Merge Duplicate Contacts in a CRM? (2027)"
slug: crm-duplicate-contacts
target_keyword: "crm duplicate contacts"
meta_description: "How to merge duplicate contacts in HubSpot, Pipedrive, Attio and Omniscient, which record to keep, what gets lost and how to stop new duplicates turning up."
type: how-to
topic: crm
updated: 2026-12-27
summary: "Which record to keep, how to merge it in four CRMs, and what a merge changes that you can't take back."
---

# How to Merge Duplicate Contacts in a CRM? (2027)

Dana Whitlock buys coffee for eleven hotels. In your CRM there are three of her.

One came from a trade show and has her mobile number. One was made by your email sync and holds two years of messages. The third was typed in by a new hire who spelled it "Whitlok", and that's the one with the open deal on it.

On Tuesday, your colleague opens Dana number one, sees no activity at all and sends her a cheerful introduction. Dana has been a customer since spring.

Merging the three takes about a minute. Merging them the right way round takes about two, and it's worth the extra one, because in most CRMs you can't undo it.

**To merge duplicate contacts, open the record you want to keep, choose Merge, pick the duplicate and check which value wins in each field. Keep the record with the most history, usually the one with the emails on it. Before you press the button, copy anything that only exists on the other one, because most CRMs can't split two contacts again.**

## Are They Really the Same Person?

Worth ten seconds. Two Tom Smiths at different companies are two Tom Smiths. A father and son who run the same business can share a name, a phone number and a building.

| What matches | Same person? |
|---|---|
| Email address | Yes |
| Name and mobile number | Almost always |
| Name and company | Probably, look at the title |
| Name only | No, until you find something else |
| Company and office phone | No, that's just the front desk |

And one that trips people up: same name, two different companies. That's often one person who changed jobs. You usually want one contact with the new company on it. But if the old company has an open deal, sort that out first, or the deal will follow her to her new job.

## Which Record Should You Keep?

Every CRM asks you for a main record, sometimes called the primary. Its values win when the two disagree. So the question is which of the three Danas is closest to the truth.

```graphic
kind: table
# Three Danas, and the one to keep
Record | What it has | Verdict
Dana, trade show | Mobile number, no activity | [- Merge in]
Dana, from email sync | Work email, 2 years of messages | [+ Keep]
Dana "Whitlok" | Open deal, wrong spelling | [- Merge in]
```

Keep the one with the history and the right email address. The mobile number and the deal come along in the merge.

People tend to keep the newest record because it looks tidy. That's how you end up with the misspelled name winning and a mail merge to "Dana Whitlok".

If two records are equally good, keep the older one. It's more likely to be the one your lists, forms and other tools already point to.

## What to Check Before You Merge

Three things can go wrong, and none of them show up on the merge screen.

- **Notes in fields.** Somebody typed "hates being called before 10" into the job title. If the other record's title wins, that's gone. Copy it into a note first.
- **Different owners.** If two reps each own a Dana, one of them is about to lose her. Tell them before the CRM does.
- **Emails that are running.** If a contact is halfway through an automated sequence, a merge can throw her out of it. In [HubSpot](https://knowledge.hubspot.com/records/merge-records), for instance, both records drop out of their active workflows when you merge, unless your account is in a beta that keeps the main one in.

## How to Merge in Your CRM

The steps are nearly the same everywhere. The fine print isn't.

### HubSpot

Open the contact you want to keep. In the left panel, click Actions, then Merge. Search for the duplicate, click the values you want to keep, and press Merge. It can take up to 30 minutes until all the activity shows up.

The second email address stays on the contact as an extra one. The lifecycle stage that's furthest along wins, so if one Dana is a customer, the merged Dana is too.

HubSpot also has a tool that finds duplicates for you, on its Professional and Enterprise subscriptions. On the contacts page, click the three dots in the upper right and choose Manage duplicates. You go through the pairs and merge or reject each one. A rejected pair doesn't come back.

There's no unmerge.

### Pipedrive

Go to Tools and apps, then Merge Duplicates. You get a list of people and organizations that look alike. Pick the primary one, click Preview, and read it slowly, because that's your last chance to turn back.

If you know about a pair the tool missed, open the contact, click More (...) and choose Merge. This one also works for deals.

Pipedrive looks for the same name plus one other match: phone, email or organization. So it won't connect "Dana Whitlock" with "Dana Whitlok". You'll have to spot that one yourself. Only admins and people with the right permission can merge, and [merged records can't be split again](https://support.pipedrive.com/en/article/merge-duplicates).

### Attio

Open the person, click the ⋮ menu in the top right corner and select Merge Records. Add the duplicate with the + on the left. The record on the right wins when they disagree, and the arrows between them swap the sides.

[Attio](https://attio.com/help/reference/managing-your-data/records/merge-and-delete-records) does one unusual thing. It creates a new record from the two, with a new ID and a new web address. Links to the old Danas in your docs or other tools won't point to the new one. It works for people and companies, one pair at a time, and you can't merge deals yet.

### Omniscient

This one's ours. New records are matched by email and website as they arrive, so the same person usually isn't added twice. When you do find a pair, open the record and choose Merge a duplicate. Emails, meetings, contacts and notes move over with it.

The difference that matters is [the Undo button](/product/clean-data/). A merge is listed in the record's history, and you can take it back.

```graphic
kind: table
# Before you press Merge
CRM | Finds the pairs | Can you take it back?
{hubspot.com} HubSpot | Yes, on higher plans | [- No]
{pipedrive.com} Pipedrive | Yes, same name plus one match | [- No]
{attio.com} Attio | Asks when it spots a match | [- No, it makes a new record]
{tryomniscient.com} Omniscient | Matches new records as they arrive | [+ Yes, Undo]
```

Something else, like Salesforce or Zoho? Look in its help center for "merge contacts" and find two answers before you start: which record wins, and whether it can be undone.

## If You Have 400 of Them

One pair is a chore. Four hundred is a project, and the temptation is to select all and merge.

Please don't, at least not first. Sort them into three piles:

1. **Same email address.** Merge these in bulk if your CRM can. The risk is close to zero.
2. **Same name and same company.** Skim the list. Ten at a time, you'll go through 100 in half an hour.
3. **Same name, nothing else.** Leave them. Most are different people, and the rest will show themselves when somebody writes to them.

Before the bulk one, export all contacts to a file. A merge you can't undo is a lot less frightening with yesterday's copy on your desktop.

And do companies before people. If "Harborview Hotels" and "Harborview Hotels LLC" are both in there, their contacts are split between two companies, and half your duplicates will be easier to judge once those are one.

If it isn't just duplicates but also dead addresses, blank fields and deals from another era, you're looking at a full cleanup, and that deserves its own afternoon.

## Where They Come From

You can merge every Friday for the rest of your life, or you can close the door they walk in through. There are only a handful:

- **Imports.** Someone uploads a list without an email column. The CRM has nothing to match on, so every row becomes a new person. HubSpot says this about its own imports, and it's true pretty much everywhere.
- **Private addresses.** Dana signs up for your newsletter with her Gmail. To the CRM, that's a stranger.
- **Typing.** A rep searches for "Dana W", sees nothing because of a typo, and adds her.
- **Two tools that both create contacts.** The website form makes one and the booking page makes another.
- **Job changes.** New company, new address, new record.

The best single rule is boring: no contact without an email address. If everybody follows that, your CRM catches most of the rest on its own.

The second best: search by email before you add someone, never by name. Names have too many spellings.

## Conclusion

Merging duplicate contacts is easy. Choosing the one to keep is the actual work: the most history, the right email address, and a quick look for the odd note hidden in a field.

Start with your 20 biggest customers. Search each company, look at the people under it and merge what you find. It's an hour, and those are the Danas you really don't want to introduce yourself to twice.

Tired of typing contacts in at all? See the [CRMs that add them from your inbox](/blog/crm-with-automatic-data-entry/).

```faq
Q: Can I undo a contact merge?
A: In HubSpot and Pipedrive, no. In Attio, the two originals become one new record, so plan as if it were final. In Omniscient, a merge can be undone from the record's history. Whatever you use, export your contacts before a big round of merging.
Q: What happens to emails and deals when I merge contacts?
A: They normally move to the record you keep, along with notes and meetings. The fields are where you can lose something, because only one value can win.
Q: Why does my CRM create duplicate contacts?
A: Usually because it had no email address to match on, or because the person used a second one. Imports without an email column are the most common cause of a large batch.
Q: Should I delete duplicates or merge them?
A: Merge, nearly always. Deleting throws away the history on that record. Delete only when it's empty: no emails, no notes, no deals.
Q: How often should I look for duplicates?
A: Once a month is enough for most small teams, plus right after every import.
```

```cta
Bring your contacts over and let the duplicates merge on the way in. Try Omniscient free.
```
