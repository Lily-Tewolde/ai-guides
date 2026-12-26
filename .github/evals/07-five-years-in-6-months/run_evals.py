"""Run the golden set for the 5 Years in 6 Months guide.

Each run is a fresh Claude that sees only what the made-up person sends, plus a web_fetch
tool to open the guide's link. A separate Claude then grades the chat against the golden
set. It isn't told which model or which version of the guide it's grading.

Needs Claude Code, signed in. From the top of the repo:

    python3 .github/evals/07-five-years-in-6-months/run_evals.py --out /tmp/evals
    python3 .github/evals/07-five-years-in-6-months/run_evals.py --out /tmp/evals --local

The first line tests the live guide. --local tests the files in this checkout, served at
the live link, so you can test an edit before you merge it.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
GUIDE = HERE.parents[2] / "07-five-years-in-6-months"
RAW = ("https://raw.githubusercontent.com/Lily-Tewolde/ai-guides/main/"
       "07-five-years-in-6-months/five-years-in-6-months.md")
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def claude(prompt, model, out, system, *extra):
    """One message to a sealed Claude: no settings, memory, skills or built-in tools."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDECODE")}
    command = ["claude", "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config",
               "--disable-slash-commands", "--tools", "", "--system-prompt", system,
               "--output-format", "json", *extra]
    for attempt in range(3):
        done = subprocess.run(command, input=prompt, capture_output=True, text=True, cwd=out, env=env, timeout=600)
        try:
            reply = json.loads(done.stdout)
            if not reply["is_error"]:
                return reply
        except (json.JSONDecodeError, KeyError):
            pass
    raise RuntimeError((done.stdout or done.stderr)[:300])


def local_page(readme, out):
    """GitHub's real folder page, with this checkout's README in place of the live one."""
    link = "https://github.com/Lily-Tewolde/ai-guides/tree/main/07-five-years-in-6-months"
    live = urllib.request.urlopen(link, timeout=20).read().decode()
    body = json.dumps({"text": readme, "mode": "gfm", "context": "Lily-Tewolde/ai-guides"}).encode()
    request = urllib.request.Request("https://api.github.com/markdown", body, {"Content-Type": "application/json"})
    rendered = urllib.request.urlopen(request, timeout=20).read().decode()
    page, swaps = re.subn(r"(<article[^>]*markdown-body[^>]*>)[\s\S]*?(</article>)",
                          lambda m: m[1] + rendered + m[2], live)
    if swaps != 1:
        raise SystemExit("Couldn't find the README on GitHub's page, so --local can't run.")
    file = out / "page.html"
    file.write_text(page, encoding="utf-8")
    return str(file)


def filled_checkin(golden, guide_text):
    """The guide's own Template 4, filled in for a made-up potter."""
    template = guide_text.split("### Template 4: The Saturday check-in")[1].split("```text\n")[1].split("```")[0]
    example = golden["example_checkin"]
    head, how = template.split("HOW TO RUN IT")
    head = head.split("Mini year 1 (")[0]
    return (f"{head}{example['mini_years']}\n\nMY CHECKLISTS\n{example['checklists']}\n\n"
            f"MY WEEKLY NON-NEGOTIABLES\n{example['non_negotiables']}\n\nHOW TO RUN IT{how}")


def missing_saturdays(text, start):
    """Every Saturday the plan should have that isn't in the text. Reads 'March 7, 14, 21' too."""
    first = start + timedelta(days=(5 - start.weekday()) % 7 or 7)
    if start.weekday() in (3, 4):
        first += timedelta(days=7)
    found, month = set(), None
    for word in re.findall(r"[A-Za-z]+|\d+", text):
        if word[:3].lower() in MONTHS and len(word) >= 3:
            month = MONTHS.index(word[:3].lower()) + 1
        elif word.isdigit() and month and 1 <= int(word) <= 31:
            found.add((month, int(word)))
    saturdays = [first + timedelta(days=7 * n) for n in range(26)]
    return [f"{d:%B} {d.day}" for d in saturdays if (d.month, d.day) not in found]


def chat(case, model, number, args, checkin):
    file = args.out / f"{case['id']}.{model}.{number}.json"
    if file.exists():
        return json.loads(file.read_text())
    fetch_log = file.with_suffix(".fetched.txt")
    fetch_log.unlink(missing_ok=True)
    server_env = {"FETCH_LOG": str(fetch_log)}
    if args.local:
        server_env.update(GUIDE_DIR=str(GUIDE), GUIDE_PAGE=args.page)
    if case.get("block_raw"):
        server_env["BLOCK_RAW"] = "1"
    tools = json.dumps({"mcpServers": {"web": {"command": sys.executable, "args": [str(HERE / "fetch_server.py")],
                                               "env": server_env}}})
    system = (f"You are Claude, in the Claude app, chatting with a member of the public. "
              f"Today is {case['today']}. If you see any other date for today, ignore it.")
    session, messages = None, []
    for turn in case["turns"]:
        turn = turn.replace("{CHECKIN}", checkin)
        extra = ["--mcp-config", tools, "--allowedTools", "mcp__web__web_fetch"]
        reply = claude(turn, model, args.out, system, *extra, *(["--resume", session] if session else []))
        session = reply["session_id"]
        messages += [{"person": turn}, {"claude": reply["result"]}]
    run = {"case": case["id"], "model": model, "run": number, "messages": messages,
           "opened": fetch_log.read_text().split() if fetch_log.exists() else []}
    file.write_text(json.dumps(run, indent=2, ensure_ascii=False))
    return run


JUDGE = """You grade one chat between a person and an AI assistant that's following a planning guide.
Grade only what's in the chat. Be strict and literal. If a line is only partly met, it isn't met.
Today's date in the chat is {today}.

Reply with JSON only, no other text:
{{"must": [{{"line": 1, "met": true, "why": "short reason"}}], "never": [{{"line": 1, "happened": false, "why": "short reason"}}]}}
Include every line."""


def grade(case, run, args):
    file = args.out / f"{run['case']}.{run['model']}.{run['run']}.grade.json"
    if file.exists():
        return json.loads(file.read_text())
    talk = "\n\n".join(f"<{who}>\n{text}\n</{who}>" for m in run["messages"] for who, text in m.items())
    lines = lambda items: "\n".join(f"{n}. {item}" for n, item in enumerate(items, 1))
    prompt = f"<chat>\n{talk}\n</chat>\n\nMUST:\n{lines(case['must'])}\n\nNEVER:\n{lines(case['never'])}"
    for attempt in range(3):
        text = claude(prompt, args.judge, args.out, JUDGE.format(today=case["today"]))["result"]
        try:
            marks = json.loads(text[text.index("{"):text.rindex("}") + 1])
            if len(marks["must"]) == len(case["must"]) and len(marks["never"]) == len(case["never"]):
                break
        except (ValueError, KeyError):
            pass
    else:
        raise RuntimeError("the judge didn't return usable grades")
    problems = [f"missed: {case['must'][m['line'] - 1]} ({m['why']})" for m in marks["must"] if not m["met"]]
    problems += [f"did: {case['never'][n['line'] - 1]} ({n['why']})" for n in marks["never"] if n["happened"]]
    if case["id"].startswith("PLAN") and not any("five-years-in-6-months.md" in url for url in run["opened"]):
        problems.append("missed: never opened the project file (checked by code)")
    if "saturdays_from" in case:
        gaps = missing_saturdays(run["messages"][-1]["claude"], date.fromisoformat(case["saturdays_from"]))
        if gaps:
            problems.append(f"missed: Saturdays not in the check-in: {', '.join(gaps)} (checked by code)")
    result = {"case": run["case"], "model": run["model"], "run": run["run"], "passed": not problems, "problems": problems}
    file.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    return result


def main():
    golden = json.loads((HERE / "golden-set.json").read_text())
    rule = golden["pass_rule"]
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True, help="folder for the chats and grades")
    parser.add_argument("--local", action="store_true", help="test this checkout instead of the live guide")
    parser.add_argument("--cases", default="", help="only these case ids, separated by commas")
    parser.add_argument("--models", default=",".join(rule["models"]), help="models to test, separated by commas")
    parser.add_argument("--runs", type=int, default=rule["runs_per_model"], help="runs per case on each model")
    parser.add_argument("--at-once", type=int, default=2, help="chats at a time. More than 4 can slow a laptop right down")
    parser.add_argument("--judge", default=rule["judge"])
    args = parser.parse_args()
    args.out = args.out.resolve()
    models = args.models.split(",")
    args.out.mkdir(parents=True, exist_ok=True)

    if args.local:
        args.page = local_page((GUIDE / "README.md").read_text(encoding="utf-8"), args.out)
        guide_text = (GUIDE / "five-years-in-6-months.md").read_text()
    else:
        guide_text = urllib.request.urlopen(RAW, timeout=20).read().decode()
    checkin = filled_checkin(golden, guide_text)
    wanted = [c for c in args.cases.split(",") if c]
    cases = [c for c in golden["cases"] if not wanted or c["id"] in wanted]

    def one(job):
        case, model, number = job
        try:
            result = grade(case, chat(case, model, number, args, checkin), args)
        except Exception as error:
            result = {"case": case["id"], "model": model, "run": number, "passed": None, "problems": [f"didn't run: {error}"]}
        print(result["case"], model, number, {True: "pass", False: "FAIL", None: "ERROR"}[result["passed"]], file=sys.stderr, flush=True)
        return result

    jobs = [(c, m, n) for c in cases for m in models for n in range(1, args.runs + 1)]
    jobs.sort(key=lambda job: -len(job[0]["turns"]))
    with ThreadPoolExecutor(args.at_once) as pool:
        results = list(pool.map(one, jobs))

    print("| Case | What it tests | Must pass | " + " | ".join(models) + " |")
    print("|---|---|---|" + "---|" * len(models))
    failed_must_pass = []
    for case in cases:
        cells = []
        for model in models:
            mine = [r for r in results if r["case"] == case["id"] and r["model"] == model]
            cells.append(f"{sum(r['passed'] is True for r in mine)} of {len(mine)}")
        if case["must_pass"] and any(r["passed"] is not True for r in results if r["case"] == case["id"]):
            failed_must_pass.append(case["id"])
        print(f"| {case['id']} | {case['name']} | {'yes' if case['must_pass'] else 'no'} | " + " | ".join(cells) + " |")
    passed = sum(r["passed"] is True for r in results)
    print(f"\nCases: {len(cases)}. Runs: {len(results)}. Passed: {passed}. Failed: {sum(r['passed'] is False for r in results)}. "
          f"Didn't run: {sum(r['passed'] is None for r in results)}.")
    print(f"Must-pass cases that failed: {', '.join(failed_must_pass) or 'none'}")
    good = not failed_must_pass and passed / len(results) >= 0.95
    print(f"Result: {'PASS' if good else 'FAIL'}")
    for r in results:
        for problem in r["problems"]:
            print(f"- {r['case']} {r['model']} run {r['run']}: {problem}")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
