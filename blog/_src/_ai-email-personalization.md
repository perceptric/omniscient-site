---
title: "AI Email Personalization: A Practical Guide (2027)"
slug: ai-email-personalization
target_keyword: "ai email personalization"
meta_description: "Use AI to personalize emails without sounding like AI: what to feed it, a prompt for a whole list, four openers judged one by one and a quick check to copy."
type: how-to
topic: crm
updated: 2026-12-27
summary: "How to get a true, specific first line for every person on your list, and catch the ones that only look personal."
---

# AI Email Personalization: A Practical Guide (2027)

"Hi Sam, I was really impressed by your background in hospitality."

You've had this email. I've had this email. It has your name in it, and your industry, and it was obviously written to nobody. If anything it's worse than a plain one, because somebody went to the trouble of pretending.

That's what most AI personalization looks like: a compliment, assembled from a job title. And it happens because the AI was given a name, a title and a company, and told to be personal. What else was it going to do?

Give it something real and it gets surprisingly good. It can read 40 restaurant reviews in the time you read one, and tell you that three people complained they couldn't hear each other.

**AI email personalization works when you give the AI a true, specific fact about each person, have it write only the first line or two, and read every line before it goes out. The facts come from places like reviews, job ads, news and your own CRM notes. A name and a job title aren't enough.**

## Four kinds of personal

It helps to be honest about which one you're doing.

| Level | Sounds like | Worth doing? |
|---|---|---|
| Name and company | "Hi Sam, I see you work at Olive & Thyme" | It's a mail merge. Fine, but not personal |
| Role or industry | "As a restaurant owner, you know how hard staffing is" | True of everyone on the list |
| Something about them | "Two of your reviews this month mention the noise on Fridays" | Yes. This is the one |
| Something about them that needs you | "...and the bare brick wall in your photos is probably why" | The best. Hard to fake |

AI gets you from level two to level three, for a whole list, in an afternoon. Level four is where you come in, since it takes someone who knows what brick does to sound.

## Step 1: Decide what fact you're after

Don't ask the AI to "research" people. Decide what you'd look for if you had all day.

Say you sell acoustic panels to restaurants. What would make a noisy restaurant worth writing to? Guests who say it's loud. So the fact is: *a recent review that mentions noise, and what exactly it says.* You've just turned a vague job into one a computer can do.

A few others, for other trades:

| You sell | Look for |
|---|---|
| Payroll or HR help | Job ads, and how many are open at once |
| Websites | What's broken on their phone version |
| Translation | Which languages they sell in, and which are missing |
| Accounting | A new branch, a new company, a filing date |
| Anything, to someone you've talked to before | What they told you last time |

That last row is the one people forget. The most personal thing you could ever write to someone is what they told you themselves in May. It's in your notes, if you kept any.

## Step 2: Put the facts in a sheet

One row per person, and a column for the fact, copied word for word, with the link.

| Name | Place | What we found | Source |
|---|---|---|---|
| Sam | Olive & Thyme | "Lovely food, but on Friday we were shouting across the table" (Nov) | review link |
| Ines | Casa Norte | "Go at lunch, the evenings are deafening" (Dec) | review link |
| Marcus | The Copper Pot | Nothing about noise. Opened a second room in October | their site |
| Greta | Lindqvist's | Nothing found | |

An AI app that can browse the web can fill in this column for you. Have it give you the exact quote and the link, and open each link before you use the fact. AI sometimes remembers a review that nobody ever wrote.

Look at Greta. **"Nothing found" is a perfectly good answer.** It means Greta gets a good plain email, with no invented compliment. Tell the AI that explicitly, or it'll find something anyway to be polite.

And keep it to things people have put out there for the public or told you directly. A review of their restaurant is fair. Their holiday photos aren't.

## Step 3: Let AI write one line

Only the opener. You write the rest of the email once, properly, and it stays the same for everybody. That way, most of what goes out has been read by a human being with full attention.

```
You'll get a list of restaurant owners. For each row,
write ONE opening line for an email from me. I sell
acoustic panels.

Rules:
- Use only the "What we found" column. Add nothing.
- Under 20 words. Plain, friendly, no compliments.
- Mention the fact, not how you found it.
- Don't quote a guest's words back in full. It stings.
- If "What we found" says nothing about noise, use the
  fact without linking it to noise.
- If it says "Nothing found", write SKIP.

Return a table: Name | Opening line
```

The fourth rule is worth a pause. Reading "we were shouting across the table" from a stranger, first thing in the morning, isn't a nice start for Sam. The same fact can be put kindly.

## Step 4: Read every line, and be strict

This is what might come back, and what I'd do with it:

```graphic
kind: rows
# Four openers, judged
"Fridays sound like a good problem to have at Olive & Thyme, apart from the actual sound." | [+ Send] | True, kind, and only for Sam
"I noticed that guests find your evenings deafening." | [- Rewrite] | True, and it hurts. Try "Your evenings are clearly popular"
"Congratulations on your successful expansion!" | [~ Fix] | Which one? Say "the second room"
"SKIP" | [= Plain email] | Greta gets the version without an opener
```

Read them as the recipient. For each one ask three things: is it true, could it be sent to anybody else, and would I say this to their face at the bar?

You'll reject more than you'd expect in the first batch. Add a rule for each mistake you see twice, and the second batch will need much less.

## The finished email

Here's Sam's. The subject and the first line are his. The rest went to all 60 on the list.

> **Subject:** Friday nights at Olive & Thyme
>
> Hi Sam,
>
> Fridays sound like a good problem to have at Olive & Thyme, apart from the actual sound.
>
> When a room has brick, glass and a hard floor, voices bounce. So people talk louder, and that bounces too. A few soft panels on the ceiling break the circle. Guests don't notice them. They notice they've stopped leaning in.
>
> If you send me a photo of the room, I'll tell you where I'd put them and roughly what it costs. No visit needed.
>
> Leo

Would you know that AI touched it? I don't think Sam would, or would mind. It's true, it's about his Fridays, and there's something in it for him.

## How much time does it save?

Let's do 60 restaurants, all by hand first. Six minutes each to look, find something and write a line comes to six hours.

With AI doing the reading and the first draft:

| Job | Time |
|---|---|
| Building the sheet and the prompt | 40 min |
| Checking the facts, 60 links at half a minute | 30 min |
| Reading and fixing 60 openers at a minute each | 60 min |
| **Total** | **2 h 10 min** |

So roughly four hours back. What you don't get back is the checking, and I'd be suspicious of anyone who says you can skip it. The whole point was that somebody paid attention.

## Where you can do this

**A chat app and a spreadsheet.** ChatGPT, Claude or Gemini, with the sheet pasted in. For lists under a hundred, it's all you need.

**Gmail's mail merge.** On the paid Google plans that include it, any column in your Google Sheet can become a tag in the email. So make a column called Opener, and insert @opener where the first line goes. It can't fill in the subject line, and it adds an unsubscribe link at the bottom on its own.

**Your CRM.** The advantage here is the last row of the "look for" table: it knows what people told you. [Omniscient](/product/outreach/) is our product. You describe who you want to reach, Otto drafts the emails, and you read them before the first one leaves. For people you've already talked to, Otto writes from [the history on their record](/product/email-sync/), which beats any review.

![Otto in Omniscient writing a reply that uses the customer's own request: pricing for more seats and an answer about single sign-on](/assets/blog/product/otto-email-draft.webp "The best material is what they've already told you")

If you mostly send a monthly newsletter to thousands of people, though, you want an email marketing tool, and simple groups will do more for you than AI openers.

## Mistakes that give you away

- **Complimenting something you clearly haven't seen.** "Loved your website" fools nobody.
- **The same skeleton every time.** If all 60 openers start with "I noticed that", two of those people will know each other.
- **Too much detail.** One fact is thoughtful. Four facts is a dossier.
- **A personal opener on a generic pitch.** If line two could go to anyone, line one feels like a trick. The fact and the offer have to belong together.
- **Old facts.** Congratulating someone on a job they've since left is a bad way to say hello.

## Conclusion

AI is a very fast reader and a decent writer with no idea what's true. So give it facts, let it write one line, and check that line as if your name was on it. Which it is.

Start with ten people. Find the facts yourself this time, so you know what good ones look like. Then hand the reading over for the next fifty.

```faq
Q: What is AI email personalization?
A: Using AI to adapt an email to each reader, usually by turning a fact about them into an opening line. The useful kind starts from something specific, such as a review or an earlier conversation, and goes beyond a name and a job title.
Q: How do I stop AI from making things up about people?
A: Give it the facts in a column and tell it to use only those. Ask for a link next to each fact, and let it answer "nothing found". Then check the links before you send.
Q: Should AI write the whole email?
A: You can let it, but for a list I'd have it write the first line only. You write the main text once and carefully, and everyone gets that version.
Q: Is it okay to use public information to personalize an email?
A: Business information that people published themselves, such as job ads, news or reviews of their business, is usually fine to mention. Stay away from private life. Privacy rules differ by country, so check the ones that apply to your readers.
Q: Does personalization work for follow-ups too?
A: Yes, and it's easier. You already have the best material, which is what they said last time.
```

```cta
Write to people from what you know about them, and check every email before it goes out.
```
