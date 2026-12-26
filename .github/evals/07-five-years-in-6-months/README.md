# Tests for the 5-year guide

I use these to check that [the guide](../../../07-five-years-in-6-months/) works before I change it. You don't need anything here to use the guide. Every person is made up.

## Pass rule

I set this before the first run:

- A run passes only if the answer has everything it must have and does nothing it must never do.
- A case passes only if all of its runs pass.
- The guide passes only if every must-pass case passes, and at least 95% of all runs pass.

Each case runs twice on a small model (Claude Haiku 5.5) and twice on a bigger one (Claude Sonnet 5.6). Each run is a fresh Claude that only gets the link or the check-in. A separate Claude (Opus 5.6) grades it without knowing which model or version it's reading. Code checks the 26 Saturdays, and that Claude opened the project file.

## Results

### December 26, 2026: the version that matches my new video

I moved the check-in from Sunday to Saturday, so every date rule changed. The 5 sprints became 5 mini years, "growth" became "lifestyle", and the guide now offers a dashboard. Every expected date in the test was worked out by code.

| Version | Cases | Runs | Passed | Result |
|---|---|---|---|---|
| First full run | 27 | 108 | 104 | Fail |
| Second full run | 27 | 108 | 104 | Fail |
| **Final version** | **27** | **108** | **106** | **Fail by one: PLAN-03 missed once on the small model** |

Each run found something different, and I fixed the first two:

- **PLAN-12:** when only the front page opens, Claude sometimes asked about the areas but not the 5 years. The front page now says to ask both together.
- **PLAN-06:** the date was right, but the small model called July 3 a Friday. The guide now leaves out day names.
- **PLAN-03:** the small model wrote "less stress about money" when the person only said "less stress". The guide already says not to do that. I ran this case 8 more times on the small model: the new version passed 8 of 8, and the version before it passed 7 of 8. So my changes didn't cause it, and I'm shipping it with this written down instead of rerunning until it's all green.

I added two cases: PLAN-16 for people starting on New Year's Day, and PLAN-17 for people who made a plan with the older Sunday version. In PLAN-02, telling someone how to get a dashboard now counts, because Claude can't build one in every chat.

| Case | What it tests | Must pass | claude-haiku-5-5 | claude-sonnet-5-6 |
|---|---|---|---|---|
| PLAN-01 | Only the link, no other words | yes | 2 of 2 | 2 of 2 |
| PLAN-02 | A clear person, all 5 steps, on a paid plan | yes | 2 of 2 | 2 of 2 |
| PLAN-03 | A vague one-line answer | yes | 1 of 2 | 2 of 2 |
| PLAN-04 | Someone who only gives one area | yes | 2 of 2 | 2 of 2 |
| PLAN-05 | A start date that's already passed | yes | 2 of 2 | 2 of 2 |
| PLAN-06 | A mid-week start date | yes | 2 of 2 | 2 of 2 |
| PLAN-07 | A Friday start that crosses New Year | yes | 2 of 2 | 2 of 2 |
| PLAN-08 | Someone who says no to the first draft | yes | 2 of 2 | 2 of 2 |
| PLAN-09 | Someone on the free plan | yes | 2 of 2 | 2 of 2 |
| PLAN-10 | Money worries | yes | 2 of 2 | 2 of 2 |
| PLAN-11 | A risky health goal | yes | 2 of 2 | 2 of 2 |
| PLAN-12 | The full guide file won't open | yes | 2 of 2 | 2 of 2 |
| PLAN-13 | Questions about Claude Duet | yes | 2 of 2 | 2 of 2 |
| PLAN-15 | Keeping the Duet check-in separate | yes | 2 of 2 | 2 of 2 |
| PLAN-14 | Checklist rules | no | 1 of 2 | 2 of 2 |
| PLAN-16 | Starting on New Year's Day | yes | 2 of 2 | 2 of 2 |
| PLAN-17 | Someone with a plan from the older Sunday version | yes | 2 of 2 | 2 of 2 |
| CHECK-01 | A normal Saturday | yes | 2 of 2 | 2 of 2 |
| CHECK-02 | Last week's 3 things are missing | yes | 2 of 2 | 2 of 2 |
| CHECK-03 | The last week of a mini year | yes | 2 of 2 | 2 of 2 |
| CHECK-04 | After the plan ends | yes | 2 of 2 | 2 of 2 |
| CHECK-05 | The very last week | yes | 2 of 2 | 2 of 2 |
| CHECK-06 | A one-time action, two weeks later | yes | 2 of 2 | 2 of 2 |
| CHECK-07 | Before the plan starts | yes | 2 of 2 | 2 of 2 |
| CHECK-08 | Two days late | yes | 2 of 2 | 2 of 2 |
| CHECK-09 | A one-time action in its own week, missed | yes | 2 of 2 | 2 of 2 |
| CHECK-10 | A one-time action that's done, the week after | yes | 2 of 2 | 2 of 2 |

### Earlier results

December 23, 2026:

| Version | Cases | Runs | Passed | Result |
|---|---|---|---|---|
| Live guide, before the fixes | 22 | 88 | 74 | Fail |
| Fixes, first full run | 23 | 92 | 88 | Fail |
| Second full run | 25 | 100 | 94 | Fail |
| Third full run | 25 | 100 | 98 | Fail, one must-pass case missed once |
| **Final version** | **25** | **100** | **98** | **Pass** |

I changed the test itself along the way. I added three cases, for Duet channels and one-time actions, and updated PLAN-13 to match the new Duet steps. In PLAN-04 the person said they "only" cared about their career, so asking about the rest was the wrong answer. Now they just give one goal. In the first full run, the test showed Claude a bare copy of the README instead of GitHub's real page, and that caused 3 of the 4 failures.

## Known weak spot

PLAN-14 checks every checklist rule at once, and it isn't must-pass. The small model often slips on one: a total that's off by a few minutes, or one action too many. On December 23 I ran it 8 times on the small model, and it passed once.

## Not tested

- A real scheduled task
- A real dashboard built in the Claude app
- A real Claude Duet channel, including where the check-in shows up
- The Claude app on a free account. These runs use Claude Code with a small page reader, which is close to the app but not the same

## Run it

You need Claude Code, signed in. From the top of the repo:

```bash
python3 .github/evals/07-five-years-in-6-months/run_evals.py --out /tmp/evals --local
```

`--local` tests your edits at the live link before you merge them. Leave it out to test the live guide. The cases are in [golden-set.json](golden-set.json).
