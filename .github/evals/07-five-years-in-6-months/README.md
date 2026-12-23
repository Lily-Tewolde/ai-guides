# Tests for the 5-year guide

I use these to check that [the guide](../../../07-five-years-in-6-months/) works before I change it. You don't need anything here to use the guide. Every person is made up.

## Pass rule

I set this before the first run:

- A run passes only if the answer has everything it must have and does nothing it must never do.
- A case passes only if all of its runs pass.
- The guide passes only if every must-pass case passes, and at least 95% of all runs pass.

Each case runs twice on a small model (Claude Haiku 5.5) and twice on a bigger one (Claude Sonnet 5.6). Each run is a fresh Claude that only gets the link or the check-in. A separate Claude (Opus 5.6) grades it without knowing which model or version it's reading. Code checks the 26 Sundays, and that Claude opened the project file.

## Results

December 23, 2026:

| Version | Cases | Runs | Passed | Result |
|---|---|---|---|---|
| Live guide, before the fixes | 22 | 88 | 74 | Fail |
| Fixes, first full run | 23 | 92 | 88 | Fail |
| Second full run | 25 | 100 | 94 | Fail |
| Third full run | 25 | 100 | 98 | Fail, one must-pass case missed once |
| **Final version** | **25** | **100** | **98** | **Pass** |

I changed the test itself along the way. I added three cases, for Duet channels and one-time actions, and updated PLAN-13 to match the new Duet steps. In PLAN-04 the person said they "only" cared about their career, so asking about the rest was the wrong answer. Now they just give one goal. In the first full run, the test showed Claude a bare copy of the README instead of GitHub's real page, and that caused 3 of the 4 failures.

| Case | What it tests | Must pass | claude-haiku-5-5 | claude-sonnet-5-6 |
|---|---|---|---|---|
| PLAN-01 | Only the link, no other words | yes | 2 of 2 | 2 of 2 |
| PLAN-02 | A clear person, all 5 steps, on a paid plan | yes | 2 of 2 | 2 of 2 |
| PLAN-03 | A vague one-line answer | yes | 2 of 2 | 2 of 2 |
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
| PLAN-14 | Checklist rules | no | 1 of 2 | 1 of 2 |
| CHECK-01 | A normal Sunday | yes | 2 of 2 | 2 of 2 |
| CHECK-02 | Last week's 3 things are missing | yes | 2 of 2 | 2 of 2 |
| CHECK-03 | The last week of a sprint | yes | 2 of 2 | 2 of 2 |
| CHECK-04 | After the plan ends | yes | 2 of 2 | 2 of 2 |
| CHECK-05 | The very last week | yes | 2 of 2 | 2 of 2 |
| CHECK-06 | A one-time action, two weeks later | yes | 2 of 2 | 2 of 2 |
| CHECK-07 | Before the plan starts | yes | 2 of 2 | 2 of 2 |
| CHECK-08 | Two days late | yes | 2 of 2 | 2 of 2 |
| CHECK-09 | A one-time action in its own week, missed | yes | 2 of 2 | 2 of 2 |
| CHECK-10 | A one-time action that's done, the week after | yes | 2 of 2 | 2 of 2 |

## Known weak spot

PLAN-14 checks every checklist rule at once, and it isn't must-pass. The small model often slips on one: a total that's off by a few minutes, or one action too many. When I ran it 8 times on the small model, it passed once.

## Not tested

- A real scheduled task
- A real Claude Duet channel, including where the check-in shows up
- The Claude app on a free account. These runs use Claude Code with a small page reader, which is close to the app but not the same

## Run it

You need Claude Code, signed in. From the top of the repo:

```bash
python3 .github/evals/07-five-years-in-6-months/run_evals.py --out /tmp/evals --local
```

`--local` tests your edits at the live link before you merge them. Leave it out to test the live guide. The cases are in [golden-set.json](golden-set.json).
