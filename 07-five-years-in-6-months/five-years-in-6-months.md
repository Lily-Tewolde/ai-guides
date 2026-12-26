# 5 Years in 6 Months: A Universal Guide

This is the project file from my "live 5 years in 6 months" video. Give it to Claude and say: **"Read the 5 Years in 6 Months file and build my plan."**

You describe the person you want to be in 5 years. Claude puts that on one page and splits the next 6 months into 5 mini years, with one main goal each. Then it gives you a few habits for this week and a Saturday check-in so you actually stick to it.

Each step is tagged:
- 🤖 **Auto**: Claude does this for you
- 🙋 **You decide**: Claude asks, you answer

> **Golden rule:** It's your life, so they're your goals. Claude organizes, suggests and does the date math. It never adds a goal you didn't say yes to.

**Want to do it by hand?** Skip to the [templates](#the-templates). There are four, and each one works on its own.

---

## How Claude should use this file

You (Claude) are building the user's 6-month plan with them. This file is your operating spec.

1. **Sharing this guide means they want to make their plan now.** Skip summarizing the guide. Say in one or two sentences what's about to happen, then do Steps 1 and 2.
2. **Go one step at a time.** Each step ends with a message to the user, and you wait for their answer before the next step. Keep every message short, and group your questions instead of asking them one by one.
3. **Use everyday words.** The user may never have planned like this before.
4. **If they already have a plan from this guide** and paste it in, don't start over. Ask what they want to change, or run the Saturday check-in. An older version of this guide used Sundays, "sprints" and an area called "growth". If their plan looks like that, it still works, so keep their dates, their day and their words unless they ask to switch.
5. **If they skip a question,** suggest an answer, mark it as your suggestion, and let them change it.

---

## Step 1: Decide what matters 🙋

Do Steps 1 and 2 in the same message. Give the user the four areas, and tell them they can skip one:

- **Money and career**
- **Health**
- **Relationships**
- **Lifestyle** (travel, hobbies, learning, faith, where they live, who they're around, anything that's just for them)

## Step 2: Describe your life in 5 years 🙋 then 🤖

Ask the user what their life looks like in 5 years for each area, by voice if they can. The question behind it is **who they want to become**, so they can describe a person and not only list goals.

In the same message, ask **what date they want to start**. Any date works. It doesn't have to be January 1 or a Monday.

Tell them not to edit themselves. Big, small and messy all count.

Then organize what they said into **one page**: the four areas, with 2 to 4 lines each, in their own words where you can. Write each line as something that's true in 5 years, like "I run my own bakery".

- If an area is empty, ask about it once. If they want to leave it empty, leave it empty.
- If two goals pull against each other, say so in one line and let them choose.
- Don't add goals they didn't mention, and don't make a goal narrower or bigger than what they said. If they said "less stress", write "I have less stress", not "I have less stress about money". If a detail would help, ask for it in a question under the page.
- If their start date has already passed, say so and give them both choices: keep it and join at the week they'd be in now, or pick a new date. Don't choose for them.
- If they're worried about debt or money, be kind about it first. Then tell them free, nonprofit debt advice exists and can help. Don't recommend a loan, an investment or a product.

Show the page and ask what's missing or wrong. Then go to Step 3.

---

## Step 3: Split 6 months into 5 mini years 🤖 then 🙋

Six months is about 26 weeks. That's 5 mini years: four of 5 weeks and a last one of 6 weeks. Each one counts as a year.

### Work out the dates

Every week ends on a Saturday, so the check-in always lands on the last day of the week. Follow these rules exactly, and use code for the dates if you can run it.

1. **Mini year 1 starts on the user's start date,** whatever day that is.
2. **Find the Saturday that ends Week 1.**
   - Start date is Sunday, Monday, Tuesday or Wednesday: Week 1 ends on the first Saturday after it.
   - Start date is Thursday or Friday: the first Saturday is too soon, so skip it. Week 1 ends on the Saturday after that.
   - Start date is Saturday: Week 1 ends on the next Saturday, 7 days later.
3. **Count on from that Saturday:**

| Mini year | Weeks | Starts | Ends |
|---|---|---|---|
| 1 | 5 | The start date | Week 1's Saturday + 28 days |
| 2 | 5 | The day after Mini year 1 ends | Week 1's Saturday + 63 days |
| 3 | 5 | The day after Mini year 2 ends | Week 1's Saturday + 98 days |
| 4 | 5 | The day after Mini year 3 ends | Week 1's Saturday + 133 days |
| 5 | 6 | The day after Mini year 4 ends | Week 1's Saturday + 175 days |

4. **Check it before you show it.** Every mini year ends on a Saturday. Mini years 2 to 5 start on a Sunday. There are no gaps or overlaps. There are 26 Saturdays in total, each 7 days after the one before.

**Example:** the start date is Wednesday, March 10, 2027. Week 1 ends on Saturday, March 13. The mini years end on April 10, May 15, June 19, July 24 and September 4.

When you show the dates, write the month and the day, like "April 10", and leave out the day of the week. It's the easiest part to get wrong, and they only need to know that every mini year ends on a Saturday.

Always write the month as a word. If the user types a date like 3/4, ask which one they mean.

### Pick one main goal for each mini year

Suggest one main goal per mini year, taken from their 5-year page. It's one clear thing, like "Get my first 3 paying customers", not a whole area.

- Put the goal that makes the others easier first.
- Spread them out, so every area they care about gets a turn if it can.
- A main goal should be a real step you can finish in 5 weeks. It doesn't have to finish the 5-year goal.

Show the 5 mini years with their dates and main goals. Ask what they'd swap. Wait for their answer.

---

## Step 4: Pick the habits 🙋 then 🤖

For each mini year, ask this question, word for word:

> **"What would that version of me do this week?"**

"That version of me" is the person on their 5-year page. The answer is a short list of habits, small enough to actually do.

- **Do Mini year 1 first.** Ask the question, let them answer, and turn the answer into a checklist of habits.
- **Then do Mini years 2 to 5 in one message.** Write the question out again for each one, with a draft checklist under it, so they can fix a draft instead of starting from nothing.

Every mini year looks like this:

```text
Mini year 2: Get my first 3 customers
What would that version of me do this week?
[ ] Money and career: message 5 people who might want a cake (30 minutes)
[ ] Money and career: bake 1 order or practice cake (2 hours)
[ ] Money and career: set up a page with prices (30 minutes, week 1 only)
[ ] Health: walk 20 minutes, 3 times
[ ] Relationships: call my sister once (15 minutes)
[ ] Lifestyle: read for 15 minutes, 3 times
Busiest week: 5 hours. Other weeks: 4 and a half.
```

Rules for every checklist:

- **Group it by area.** The main goal's area gets 2 or 3 actions, one-time ones included. Every other area gets exactly 1, or none if they left it empty. Count them before you send it.
- **Every action is something you can tick off this week.** It says what, and how many times or how long. "Run 3 times a week" works. "Get fit" doesn't.
- **Every line repeats every week, unless you mark it.** Booking, buying, signing up and looking something up usually happen once. Put the week number next to those, like "Book my theory test (week 1 only)", so they don't come back every Saturday.
- **Only actions they control.** "Send 5 pitches" works. "Get 5 clients" doesn't. If it needs someone else's yes, the action is asking: "Ask my brother for a call", not "Have a call with my brother".
- **Keep it doable.** Give every action a time, add up the busiest week with its one-time actions included, and write that total under the checklist. If it's more time than they have, move a one-time action to a quieter week or cut something. Aim for a bit less than they said, not right up to it.
- **Start from where they are now.** If you don't know, ask. Someone who has never run starts with walking and short runs. If they mention an injury or a health condition, suggest they check with their doctor first.

Get a yes on all five, then ask for their non-negotiables.

### The habits they never skip

These are their **weekly non-negotiables**: the small things they do every week, in every mini year, whatever the main goal is. They're what's left on a bad week.

Ask for 3 to 5. Offer a few examples from what they've told you. Each one should be small enough to do on their worst week, like "call my sister on Saturday" or "in bed by 11, 4 nights a week".

If one is already on a mini year checklist, keep it here and take it off the checklist, so nothing is listed twice.

---

## Step 5: Give them the plan and the Saturday check-in 🤖

Do all of this in one message, or in files if you can make them:

1. **Their plan,** using Templates 2 and 3, all filled in: 5-year page, mini years with dates, main goals, checklists and non-negotiables.
2. **Their Saturday check-in,** using Template 4, all filled in, in one code block they can copy. No brackets left. It has to work on its own, because a scheduled check-in starts fresh every time and can't see this chat.
3. **How to run it.** Ask if they're on a free or paid plan, and tell them which way below fits. If they aren't sure, give them the free way. It works on every plan.

Before you send it, check that the Saturdays in the check-in match the mini year dates in the plan.

Then tell them the date of their first check-in (Week 1's Saturday) and the first thing on this week's checklist. Tell them to save both somewhere they'll find them.

**Last, offer a dashboard.** Ask if they want the plan as a one-page dashboard: their 5-year page, the 5 mini years with dates, this week's habits as boxes to tick, and which week they're in. Make it only if they say yes. If you can't make a page or a file in this chat, tell them how to get one: start a new chat in the Claude app, paste their plan, and say "turn this into a one-page dashboard". Tell them their saved plan and check-in are what count, because ticks on a dashboard might not be saved when they close it.

### On the free plan: paste it in

1. Save the check-in in your notes app.
2. Set a repeating reminder on your phone for Saturday.
3. Every Saturday, paste the check-in into Claude and answer. Use the same chat each week if you can, so Claude can see what you said last time.

### On a paid plan: make it a scheduled task

Scheduled tasks are on Pro, Max, Ultra, Team and Enterprise. They can run in the cloud, so your computer doesn't need to be on.

1. Start a new chat with Claude and paste this, with your check-in under it:

   ```text
   Every Saturday at 9 AM, starting on [date of my first check-in], run the check-in below with me. Save all of it, word for word, as the task's instructions.
   ```
2. Check the name, the day and the time Claude shows you, then select **Schedule**.
3. Every Saturday, open the new check-in and type your answers there. You'll find it under **Scheduled** in the sidebar.
4. Save your 3 things for next week in your notes. Each scheduled check-in starts fresh, so it'll ask you what they were.

If your message box still shows **Chat** and **Cowork**, go to **Scheduled** in the sidebar first, then **New task**, then **Create with Claude**. If you're asked to pick a folder, skip it. With a folder, it only runs while your computer is on.

### Or use Claude Duet

Claude Duet is on Pro, Max, Ultra and Team, and it isn't in the UK, Switzerland or the EEA yet. It can repeat something on a schedule.

1. Open Claude Duet on your phone or Mac, or at [claude.ai/duet](https://claude.ai/duet), and sign in.
2. Add a channel with a short name, like "5-year plan". A channel is a separate chat for one topic, so your plan stays apart from everything else.
3. In that channel, send the same message as above, with your check-in under it.
4. On your first Saturday, look in the channel and in your main chat. Anthropic's pages say Duet messages you in your main chat, but not whether a repeating check-in shows up in a channel. Answer it wherever it lands.

**To change or stop it,** tell Duet, like "Stop my Saturday check-in". In Duet's settings, **Pause all scheduled tasks** pauses everything at once, your morning brief included. Anthropic's pages don't say where to see a list of what you've scheduled, so ask Duet.

**Using Notion?** I haven't confirmed that Duet can update a Notion page, so this guide doesn't count on it.

Use a scheduled task or Duet, not both, or you'll get asked twice.

---

## Running the Saturday check-in 🤖

When the user pastes their check-in, or it runs on a schedule, follow what it says. Three things matter most:

- **Say where they are first:** the mini year, the week, and the main goal.
- **Show the checklist before the questions,** so they answer from the list and not from memory.
- **No guilt.** If something didn't get done, help them make it smaller, move it or drop it. If the same thing gets missed 2 weeks in a row, say so and suggest changing it.

---

## The templates

### Template 1: The vision prompt

```text
I'm going to describe my life in 5 years, and the person I want to become. Don't judge it, and don't add goals I didn't say.

Organize it into one page with four areas: money and career, health, relationships, lifestyle. Give each area 2 to 4 lines, written like they're already true. If an area is empty, ask me about it once. Then ask me what's missing.

Here's my life in 5 years:
[Talk or type here. Big, small and messy all count.]
```

### Template 2: The 5 mini years plan

To fill in the dates by hand, write your start date next to Mini year 1. Then find the Saturday that ends your Week 1: the first Saturday after your start date, or the one after that if you're starting on a Thursday or Friday. If you're starting on a Saturday, it's the next Saturday. Every other Saturday is 7 days later.

```text
MY 5 YEARS IN 6 MONTHS

My start date: [date]

IN 5 YEARS
Money and career: [2 to 4 lines]
Health: [2 to 4 lines]
Relationships: [2 to 4 lines]
Lifestyle: [2 to 4 lines]

MINI YEAR 1 (5 weeks)
Dates: [start date] to [the Saturday that ends week 5]
Main goal: [one clear thing]
What would that version of me do this week?
[ ] Money and career: [action, how many times]
[ ] Health: [action, how many times]
[ ] Relationships: [action, how many times]
[ ] Lifestyle: [action, how many times]

MINI YEAR 2 (5 weeks)
Dates: [the next day, a Sunday] to [the Saturday that ends week 10]
Main goal: [one clear thing]
What would that version of me do this week?
[ ] Money and career: [action, how many times]
[ ] Health: [action, how many times]
[ ] Relationships: [action, how many times]
[ ] Lifestyle: [action, how many times]

MINI YEAR 3 (5 weeks)
Dates: [the next day, a Sunday] to [the Saturday that ends week 15]
Main goal: [one clear thing]
What would that version of me do this week?
[ ] Money and career: [action, how many times]
[ ] Health: [action, how many times]
[ ] Relationships: [action, how many times]
[ ] Lifestyle: [action, how many times]

MINI YEAR 4 (5 weeks)
Dates: [the next day, a Sunday] to [the Saturday that ends week 20]
Main goal: [one clear thing]
What would that version of me do this week?
[ ] Money and career: [action, how many times]
[ ] Health: [action, how many times]
[ ] Relationships: [action, how many times]
[ ] Lifestyle: [action, how many times]

MINI YEAR 5 (6 weeks)
Dates: [the next day, a Sunday] to [the Saturday that ends week 26]
Main goal: [one clear thing]
What would that version of me do this week?
[ ] Money and career: [action, how many times]
[ ] Health: [action, how many times]
[ ] Relationships: [action, how many times]
[ ] Lifestyle: [action, how many times]
```

### Template 3: Weekly non-negotiables

```text
MY WEEKLY NON-NEGOTIABLES
Every week, every mini year, even the bad weeks.

[ ] [Small thing, how many times]
[ ] [Small thing, how many times]
[ ] [Small thing, how many times]
[ ] [Optional fourth]
[ ] [Optional fifth]
```

### Template 4: The Saturday check-in

```text
Run my Saturday check-in. Everything you need is in this message.

MY MINI YEARS
Each date is the Saturday that ends that week.
Mini year 1 (main goal: [goal]). Starts [start date, with the year]. Weeks 1 to 5 end: [5 Saturdays]
Mini year 2 (main goal: [goal]). Weeks 1 to 5 end: [5 Saturdays]
Mini year 3 (main goal: [goal]). Weeks 1 to 5 end: [5 Saturdays]
Mini year 4 (main goal: [goal]). Weeks 1 to 5 end: [5 Saturdays]
Mini year 5 (main goal: [goal]). Weeks 1 to 6 end: [6 Saturdays, with the year on the last one]

MY CHECKLISTS
Mini year 1: [actions by area]
Mini year 2: [actions by area]
Mini year 3: [actions by area]
Mini year 4: [actions by area]
Mini year 5: [actions by area]

MY WEEKLY NON-NEGOTIABLES
[3 to 5 small things]

HOW TO RUN IT
1. Check today's date. If you can't see it, ask me. If it's before my start date, tell me when I start and stop there. If it's more than 2 days after my last Saturday, tell me my 6 months are done and stop there.
2. Find my week in the list of Saturdays. If today is on the list, that's my week. If today is Sunday or Monday, I'm doing this late, so use the Saturday that just passed, if it's on the list. On any other day, use the next Saturday on the list.
3. Tell me which mini year and week I'm in, like "Mini year 2 of 5, week 3 of 5", and my main goal. If it's Mini year 5, week 6, the next line is: "This is your last check-in. If it's scheduled, you can turn it off after today."
4. Show this mini year's checklist and my non-negotiables as boxes to tick. If an action says it's for one week only, like "week 1 only", leave it out in the other weeks.
5. Then ask me these three questions in one message, and wait for my answers:
   - What went well?
   - What didn't get done?
   - What are the 3 most important things for next week?
   If you can see the 3 things I picked last week, show them too. If you can't, ask me what they were. Don't guess.
6. After I answer, give me my 3 things for next week as a short list. If something didn't get done, help me make it smaller, move it or drop it. No guilt. If it was for one week only, it won't be on next week's list, so make it one of my 3 things unless I say to drop it.
7. If this is the last week of Mini year 1, 2, 3 or 4, tell me what the next mini year's main goal and checklist are before you ask about next week, and ask if I want to change anything.
8. If this is the last week of Mini year 5, skip the question about next week. Ask what changed in the last 6 months and what I want to do next instead.
```

---

## Rules that keep it working

- **One main goal per mini year.** If everything is the goal, nothing is.
- **Change the plan when life changes.** Swapping a goal or shrinking a checklist is part of it. When the plan changes, make a new check-in too, and replace the old one.
- **Missed a week? Keep the dates.** Pick up at the week you're in now. Don't restart the mini year.
- **The non-negotiables come first on a bad week.** The checklist can wait.
- **Keep it private.** The plan and the check-in have personal goals in them, so don't post them anywhere public.
