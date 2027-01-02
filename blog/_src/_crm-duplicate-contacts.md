---
title: "How to Merge Duplicate Contacts in a CRM? (2027)"
slug: crm-duplicate-contacts
target_keyword: "crm duplicate contacts"
meta_description: "How to merge duplicate contacts in HubSpot, Pipedrive, Attio and Omniscient, which record to keep, what gets lost and how to stop new duplicates turning up."
type: how-to
topic: crm
updated: 2026-12-30
summary: "Which record to keep, how to merge it in four CRMs, and what a merge changes that you can't take back."
---

# How to Merge Duplicate Contacts in a CRM? (2027)

When one customer has several records in your CRM, nobody sees the full history. A rep can open the empty record and send an introduction to someone who has been buying from you for months.

This guide will help you decide which record to keep, merge it in HubSpot, Pipedrive, Attio or Omniscient, and stop most new duplicates before they start. Merging a pair takes about a minute. Allow a second minute to check it first, because you can't undo a merge in any of these four CRMs.

**To merge duplicate contacts, open the record you want to keep, choose Merge, pick the duplicate and check which value wins in each field. Keep the record with the most history, such as the one with the emails on it. Before you confirm, copy anything that only exists on the other record, because many CRMs can't split two contacts again.**

## Check that both records are the same person

Two people can share a name, and relatives who run a business together can share a phone number as well. Compare a second detail before you merge:

| What matches | Same person? |
|---|---|
| Email address | Yes |
| Name and mobile number | Almost always |
| Name and company | Probably, so compare the job titles |
| Name only | No, until you find another match |
| Company and office phone | No, because colleagues share the main number |

The same name at two different companies often means one person who changed jobs. In that case you usually want a single contact with the new company on it. If the old company has an open deal, reassign the deal to another contact there first. Otherwise it may follow the person to their new employer.

## Which record should you keep?

Every CRM asks you for a main record, sometimes called the primary. When two records disagree, its values usually win, so choose the one that's closest to the truth.

Say you supply coffee to hotels, and a buyer named Dana Whitlock is in your CRM three times. One record came from a trade show, one from your email sync, and a colleague typed in the third with a spelling mistake.

```graphic
kind: table
# Three records for one buyer
Record | What it has | What to do
From the trade show | Mobile number, no activity | [- Merge in]
From email sync | Work email, 2 years of messages | [+ Keep]
Typed in as "Whitlok" | Open deal, wrong spelling | [- Merge in]
```

The email sync record is the best one to keep, because it has the history and the right email address. The mobile number and the open deal come across in the merge.

The newest record can look tidier, but check it closely. Here, it would carry the misspelled name into every future email. If two records are equally good, keep the older one, since your lists, forms and other tools are more likely to point to it.

## What to check before you merge

Three problems are easy to miss, because the merge screen may not warn you about them:

- **Notes stored in the wrong field.** Someone may have typed "don't call before 10" in the job title. If the other record's title wins, that detail is lost, so copy it into a note first.
- **Different owners.** When two reps each own a record, one of them will lose the contact. Agree on the owner before you merge.
- **Active email sequences.** A merge can remove a contact from an automation that's still running. In [HubSpot](https://knowledge.hubspot.com/records/merge-records), both records leave their active workflows when you merge, unless your account is in a beta that keeps the main one enrolled.

## How to merge contacts in four CRMs

The steps are similar in each CRM. What differs is how each one finds duplicates and which values win.

```graphic
kind: table
# Merging in four CRMs
CRM | Finds the pairs | Can you undo it?
{hubspot.com} HubSpot | Yes, on higher plans | [- No]
{pipedrive.com} Pipedrive | Yes, same name plus one match | [- No]
{attio.com} Attio | Asks when it spots a match | [- No, it makes a new record]
{tryomniscient.com} Omniscient | Matches imports and synced mail as they arrive | [- No]
```

### HubSpot

1. Open the contact you want to keep.
2. In the left panel, click Actions, then Merge.
3. Search for the duplicate and click the values you want to keep.
4. Press Merge. It can take up to 30 minutes for all the activity to appear.

The second email address stays on the contact as an extra one. For the lifecycle stage, HubSpot keeps the one that's furthest along, so if either record is marked as a customer, the merged contact is too.

HubSpot can also find duplicates for you on its Professional and Enterprise subscriptions. On the contacts page, click the three dots in the upper right and choose Manage duplicates. You then review each pair and merge or reject it. Rejected pairs don't come back, so you won't review the same ones twice.

HubSpot has no way to unmerge contacts. Check your choices before the last click.

### Pipedrive

1. Go to Tools and apps, then Merge Duplicates, to see people and organizations that look alike.
2. Pick the primary record.
3. Click Preview and read the result carefully before you confirm.

If you know about a pair the tool missed, open the contact, click More (...) and choose Merge. This route works for deals as well.

Pipedrive looks for the same name plus one other match: phone, email or organization. A misspelled name, such as "Whitlok" for "Whitlock", won't be matched, so you'd have to find it yourself. Only admins and people with the right permission can merge, and [merged records can't be split again](https://support.pipedrive.com/en/article/merge-duplicates).

### Attio

1. Open the person, click the ⋮ menu in the top right corner and select Merge Records.
2. Add the duplicate with the + on the left.
3. Check which record is on the right, because its values win when the two disagree. Use the arrows between them to swap sides.

[Attio](https://attio.com/help/reference/managing-your-data/records/merge-and-delete-records) creates a new record from the two, with a new ID and a new web address. If your documents or other tools link to either of the old records, plan to update those links. Merging works for people and companies, one pair at a time. You can't merge deals yet.

### Omniscient

Omniscient is an agentic CRM for B2B sales teams. It adds people and companies from your inbox and calendar, and it finds new ones to sell to, so matching records is part of how it works.

1. Open the record you want to keep. For Dana, that's the one from email sync.
2. Click the three dots in the top right corner and choose Merge a duplicate.
3. Search for the other record by name, or by domain for a company, and select it.
4. Press Merge. The emails, meetings, notes and deals from the duplicate move to the record you opened.

The record you opened wins. Values already on it stay, and its blank fields can take the duplicate's values. In the coffee example, Dana's spelling stays right, the mobile number from the trade show record comes across, and so does the open deal. You'd repeat the steps for the third record.

![The Merge into Lumen Health window in Omniscient, with a search box for the duplicate and the line "Its history moves here, and values set on Lumen Health stay"](/assets/blog/product/merge-duplicate.webp "The window names the record you're keeping, so check that line before you press Merge")

A merge [can't be undone](/product/clean-data/) here either. If two records have different values in the same field, copy the one you'd lose into a note first. Field history shows who changed a value and when, which helps you decide which record is more current.

**Fewer duplicates to begin with.** Omniscient matches people by email address and companies by website. When you import a spreadsheet, the plan shows how many people and companies are new before you start. Anyone you already have only gets their blank fields filled. If the file turns out to be wrong, Undo import removes what it added.

![An import plan in Omniscient for a file of 6 rows, listing 6 new companies and 6 new people, with each column matched to a field](/assets/blog/product/import-csv.webp "The count of new people tells you whether the file matched the records you have")

A buyer who writes from a private address can still end up with a second record. To look for those, open People, sort by name and scan for pairs, or search for a company and check who's listed under it.

![The People list in Omniscient with name, email, title and company for each person](/assets/blog/product/people-list.webp "Name, email and company side by side make a repeated person easier to spot")

Merging, imports and field history are on every plan, including Free. Email sync starts at [$19 a month for the whole team](/pricing/). With the AI add-on, at $20 a month for each person who uses it, you can also ask Otto, the built-in agent, to run the Clean up data skill and list records that look alike.

### Other CRMs

If you use Salesforce, Zoho or another CRM, search its help center for "merge contacts". Before you start, find out which record wins and whether a merge can be undone.

## How to clean up hundreds of duplicates

With 400 possible duplicates, merging everything at once is risky. Some of those pairs will be different people. Export all your contacts to a file first, so you have a copy to check against, and then sort the pairs into three groups:

```steps
1. Same email address: Merge these in bulk if your CRM can. They're almost certainly the same person.
2. Same name and same company: Review these ten at a time, so each pair gets a proper look. At two minutes a pair, 100 of them take a little over three hours.
3. Same name and no other match: Leave them alone for now, since a shared name isn't enough to go on. You can merge one later if an email or call confirms it.
```

Clean up companies before people. If "Harborview Hotels" and "Harborview Hotels LLC" are both in your CRM, their contacts are split between two records. Once the companies are merged, it's much easier to see which contacts match.

If you also have dead email addresses, empty fields and very old deals, plan a full CRM cleanup and make merging one step of it.

## How to prevent new duplicates

Duplicates tend to come from a few sources:

- **Imports without an email column.** The CRM has nothing to match on, so each row can become a new person. HubSpot's help pages warn about this for its own imports.
- **Private email addresses.** A customer who signs up for your newsletter with a personal address looks like someone new.
- **Typing mistakes.** A rep searches for a name, finds nothing because it's misspelled, and adds the person again.
- **Two tools that both create contacts.** Your website form and your booking page may each add a record.
- **Job changes.** A new company and a new address often lead to a new record.

Two habits prevent many of these. First, require an email address on every contact, because that's what CRMs use most to spot a match. Second, ask your team to search by email before they add someone. Names have too many possible spellings to be reliable.

## Conclusion

The most important decision in a merge is which record to keep. Look for the longest history and the right email address, then check the other record for notes or details you'd lose.

Your 20 biggest customers are a good place to start. Search for each company, review the people under it and merge what you find, which should take about an hour. If you'd like to spend less time adding contacts by hand, compare the [CRMs that add them from your inbox](/blog/crm-with-automatic-data-entry/). We hope your next customer call starts with the whole history in one place.

```faq
Q: Can you undo a contact merge?
A: You can't in HubSpot, Pipedrive or Omniscient. Attio turns the two originals into one new record, so treat it as final. With any CRM, export your contacts before a large round of merging.
Q: What happens to emails and deals when you merge contacts?
A: They normally move to the record you keep, along with notes and meetings. Fields need more care, because only one value can win in most of them.
Q: Why does a CRM create duplicate contacts?
A: Usually because it had no email address to match on, or because the person used a second one. Imports without an email column often create the largest batches.
Q: Should you delete duplicates or merge them?
A: Merge them in nearly every case, because deleting a record also removes its history. Deleting is fine when the record has no emails, notes or deals.
Q: How often should you check for duplicates?
A: Once a month is a good pace for a small team. Check again after every import, since that's when large batches appear.
```

```cta
Import your contacts, see how many are new and merge the rest. Try Omniscient free.
```
