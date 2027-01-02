---
title: "How to Build a Sales Cadence: Steps and Examples"
slug: how-to-build-a-sales-cadence
target_keyword: "sales cadence"
meta_description: "A sales cadence is a plan for when and how you contact a prospect. Build one in six steps and copy a 15-day example with the message for every single touch."
type: how-to
topic: crm
updated: 2026-12-30
summary: "How to build a sales cadence in six steps, with a 15-day example you can copy and what to say each time."
---

# How to Build a Sales Cadence: Steps and Examples

Following up is much easier when you've already decided what to send and when. Without a plan, it's common to send one good email, get busy with a customer, and realize 12 days later that the second message never went out. The prospect hasn't said no, and the conversation has simply stalled.

A sales cadence prevents that. You choose what happens on day 1, day 3, and day 6 ahead of time, so you don't have to keep 40 different follow-ups in your head.

Below, you'll find a 15-day example to copy, followed by six steps for building your own. You'll also see how many people to add at once and how to tell whether the plan is working.

## What is a sales cadence?

**A sales cadence is a planned series of emails, calls, and messages to a potential customer, spread over a set number of days. It ends when they reply, or when you get to the last step.**

Each contact is called a touch, so one email is a touch and one call is another.

You may also hear the term "sales sequence". It means the same thing, and the choice of word mostly depends on the tool a team uses.

## A sales cadence example you can copy

Say you sell a tool that helps hotels keep track of their laundry, and you're writing to operations managers. This cadence has seven touches over 15 days:

| Day | How | What you say |
|---|---|---|
| 1 | Email | "You've got 140 rooms and one laundry room. Who counts the sheets?" |
| 1 | LinkedIn | Connect with them, and don't pitch anything |
| 3 | Call | Keep it short. If nobody picks up, leave a 15-second voicemail that mentions your email |
| 6 | Email | Something useful, like how one evening count helps you find missing linen |
| 9 | Call | Try a different time of day |
| 12 | Email | A new angle, like what happens on a full weekend when the count is wrong |
| 15 | Email | A friendly last message: "This is my last email for now. If this comes up in spring, a quick reply here will reach me." |

Three choices make this plan work well.

First, there's always at least one free day between contact days, which gives the person time to respond. Second, it alternates between email and phone, because some people rarely answer one of the two.

Third, each message makes sense on its own. It may be the only one they read, so a line like "as mentioned in my last three emails" wouldn't help them.

## How to build a sales cadence in 6 steps

### Step 1: Pick one type of person

People in different roles care about different things, even within the same company. A hotel's operations manager worries about running out of towels on a Saturday, while the owner looks at what those towels cost. One set of emails can't speak well to both.

Build your first cadence for one role. The second will be quicker to write, because you'll already know which structure suits you.

### Step 2: Choose where to reach them

Think about how your buyer spends the day. A hotel manager is often on the move with a phone close by, so a call can work well. A software developer may prefer not to answer unknown numbers but will read a thoughtful email in the evening.

Two channels, such as email and phone, are enough to start with. Three is a sensible maximum, because contact in too many places can feel intrusive and gives you more to keep track of.

### Step 3: Decide how many touches and how far apart

The right pace depends on how well the person knows you.

For someone who's never heard of you, start with six to eight touches over two or three weeks. For someone who filled in a form on your website this morning, move much faster. Call within minutes, email the same day, and try again the next day while they're still thinking about it.

![Two sales cadences side by side: a cold one with seven touches over 15 days and an inbound one with five touches over 6 days](two-cadences.svg "The warmer the person, the shorter the gaps")

"Cold" means they don't know you yet, and "inbound" means they came to you. Keep a separate cadence for each, since the timing and the first message are different.

### Step 4: Give each touch a reason

This is the most important step, because the reason is what makes a message worth reading. Before you write each one, note why you're sending it. Here are five good reasons:

- **You noticed something** about their company, like a new location
- **You have something useful,** like a checklist or a method they can try
- **You have a story** about a customer like them, as long as it's a real one
- **You have a question** that you'd genuinely like answered
- **You're closing the loop,** and making it easy for them to come back later

Try to use each reason once. If the only one you can find is "to check whether they saw the last email", remove that touch, because it gives the reader nothing new.

### Step 5: Write everything, then read it all at once

Put all your messages in one document and read them from top to bottom, the way they'd arrive in your own inbox.

Reading them together shows you what you'd miss one at a time. Several may start the same way, or you may have promised to "save time" on day 1, day 6, and day 12. Check the tone of the last email too. A line such as "it seems laundry isn't a priority for you" can sound resentful, so rewrite anything that puts pressure on the reader.

Here's what the email on day 6 could look like:

> Hi Marta,
>
> Here's something you can try without us. Ask your evening shift to count only the pillowcases for a week. They're small and easy to lose, so if the number is off, you'll know where to start looking.
>
> It should take about ten minutes a night. Would you like a simple count sheet for it?
>
> Joe

Marta can use this advice even if she never buys anything, which gives her a good reason to open Joe's next email.

### Step 6: Decide when to stop

Write your stop rules down before you send anything:

```graphic
kind: rows
# When to stop a sales cadence
They reply, even with "not now" | [- Stop] | Answer them yourself, with a personal message
They book a meeting | [- Stop] | Cancel everything that's left
They say no | [- Stop] | Thank them and make a note
They get to the end | [~ Take a break] | Wait three to six months, then try with a new reason
```

These rules matter most when your emails are automated. If someone agrees to talk and receives a scheduled "just following up" an hour later, it looks as though nobody read their reply.

If you use software for follow-ups, check that it stops by itself. [Omniscient](/product/outreach/) is an agentic CRM with outreach built in, so the cadence and the stop rules live in one workflow. Here's the 15-day hotel cadence, built as steps:

- **Days 1, 6, 12 and 15:** four email steps with waits between them, sent from your own mailbox on weekdays. You write each email, with fields such as {{first_name}} and {{company}}.
- **Day 1 on LinkedIn:** a connection request step, with an optional note of up to 200 characters.
- **Days 3 and 9:** a "Notify the owner" step that tells you to call the operations manager. You make the call on your own phone and add a note to the record.

A branch can check for a reply before any step. In the workflow below, a reply sends you a notification, and no reply sends the next email in the same thread.

![An Omniscient workflow that starts when a deal moves to Proposal, waits three days, then tells the owner if the buyer replied or sends a reply if they did not](/assets/blog/product/workflow.webp "A follow-up that checks for a reply before it does anything")

The workflow ends for a person when they reply, book a meeting or unsubscribe, which covers the first three rows of your stop rules. An out-of-office message pauses it until the day after they're back.

LinkedIn steps can work in two ways. By hand, each one waits in a to-do list with your text ready, and you send it yourself from the Chrome extension. On the Growth plan, they can go out from your own account, with a default limit of 15 requests and 40 messages a day.

![A LinkedIn profile with the Omniscient side panel showing a prepared LinkedIn message, an Insert button and two more people under Up next](/assets/blog/product/extension-todo.webp "Your own text is ready, and the next person is one click away")

Email steps start on Starter, at $19 a month for the whole team. LinkedIn automation needs Growth, at $69 a month, which includes one LinkedIn sender, and extra ones are $50 a month each. Omniscient doesn't have a phone dialer, so a team that sells mainly by phone would need a separate calling tool or a CRM with calling built in.

A spreadsheet with calendar reminders also works. If you're following up with about ten people, that's the simplest way to begin.

## How many people should you add to a sales cadence?

Start with fewer than you think you can handle. The first few days are light, and then the follow-ups for earlier contacts begin to add up.

Say you add 10 new people every working day to the seven-touch cadence above. In the first week, you're mostly sending first emails. By week three, you also have people on day 3, day 6, day 9, day 12, and day 15.

If nobody replies, that's 10 × 7 = 70 touches a day, and about 20 of them are phone calls. That's a full day of work for one person.

With 30 new people a day, you'd reach 210 touches. At that level, follow-ups get skipped, which is the problem the cadence was meant to solve.

Begin with ten a day, or five if you have other responsibilities. Add more once you've kept up comfortably for a few weeks.

## How to know if your sales cadence is working

Wait until about 100 people have gone through it, because results from a smaller group can be down to chance. Then look at two things.

**Which touch gets replies?** Say 12 out of 100 people answered. Four replied to the first email, one to the second, three talked to you on the phone, and four replied to the last email.

In this example, the last email did as well as the first. One likely reason is that it asks for very little. You could test that idea by writing the second email in the same relaxed way.

**What do they say?** Twelve replies looks like a strong result until you find that eight of them ask to be taken off your list. Count the people who wanted to talk, and track that number over time.

Then change one thing and try it with the next 100 people. A single change lets you see what made the difference.

## Common sales cadence mistakes

- **Everything happens in week one.** Three emails in three days can feel like pressure. Leave more room between them so people have time to answer.
- **Every message asks for a meeting.** Send something helpful in at least two of them without asking for anything back. It shows the reader that your emails are worth opening.
- **You always call at the same time.** If they have a team meeting at 9 today, they may well have one tomorrow too. Try the afternoon for the second call.
- **There's no closing email.** A clear, polite last message tells people where things stand, and it may prompt a reply from someone who meant to answer.
- **The plan is too complicated.** A cadence with 14 steps and three different paths takes a lot of upkeep. Begin with a simple one and add steps only when your results call for them.

## Conclusion

The best sales cadence is one you can keep up with during a busy week. Pick one type of person, plan six to eight touches, and give each one a reason.

If you're not sure where to begin, write the last email first. Make it warm and easy to answer, then use the same tone for the messages that come before it. Your next follow-up will be easier to send with a plan already in place.

```faq
Q: What is a sales cadence?
A: It's a planned series of emails, calls and messages to a potential customer over a set number of days. It helps you follow up with everyone properly, and it stops when they reply.
Q: How many touches should a sales cadence have?
A: Six to eight over two or three weeks is a good start for people who don't know you yet. If someone just asked about your product, use fewer touches and put them much closer together.
Q: What is the difference between a sales cadence and a sales sequence?
A: In everyday use, they mean the same thing. Some tools say cadence and others say sequence. Both describe when and how you contact someone.
Q: How many days should there be between touches?
A: Two or three days is a good starting point. The example in this post uses days 1, 3, 6, 9, 12 and 15. You can leave more time for busy executives, and less for people who came to you.
Q: Can you automate a sales cadence?
A: You can automate the emails and the reminders. It's better to make the calls yourself and to write to your most important prospects by hand. Whatever you automate, check that it stops as soon as someone answers.
```

```cta
Set up your follow-ups once, and they'll stop when someone replies.
```
