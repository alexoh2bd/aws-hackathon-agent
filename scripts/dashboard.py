"""Build one self-contained HTML dashboard from Harbor job folders.

    python3 scripts/dashboard.py baseline=jobs/baseline-daytona [cognee=jobs/cognee-daytona] -o jobs/dashboard.html
    python3 scripts/dashboard.py --self-test

Each ARM=DIR pair names an arm and a folder holding one or more Harbor job runs. Every trial found
under DIR counts toward that arm. Standard library only. The page embeds judge reasoning from the
task rubrics, so keep it local.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from statistics import mean


def _seconds(span: dict | None) -> float | None:
    if not span or not span.get("started_at") or not span.get("finished_at"):
        return None
    start = datetime.fromisoformat(span["started_at"].replace("Z", "+00:00"))
    end = datetime.fromisoformat(span["finished_at"].replace("Z", "+00:00"))
    return (end - start).total_seconds()


def load_trial(result_path: Path, arm: str) -> dict:
    r = json.loads(result_path.read_text())
    trial_dir = result_path.parent
    rewards = (r.get("verifier_result") or {}).get("rewards") or {}
    agent = r.get("agent_result") or {}
    criteria = []
    details = trial_dir / "verifier" / "reward-details.json"
    if details.is_file():
        for rubric, body in json.loads(details.read_text()).items():
            for c in (body or {}).get("criteria", []):
                criteria.append({"rubric": rubric, "id": c.get("id"), "passed": (c.get("value") or 0) >= 1,
                                 "description": c.get("description", ""), "reasoning": c.get("reasoning", "")})
    steps, memory_steps = 0, 0
    trajectory = trial_dir / "agent" / "trajectory.json"
    if trajectory.is_file():
        for step in json.loads(trajectory.read_text()).get("steps", []):
            steps += 1
            memory_steps += "cognee" in json.dumps(step.get("tool_calls") or step.get("message") or "").lower()
    exc = r.get("exception_info") or {}
    return {
        "arm": arm,
        "task": r["task_name"].split("/")[-1],
        "trial": r["trial_name"],
        "reward": rewards.get("reward"),
        "all_pass": rewards.get("all_pass"),
        "passed": sum(c["passed"] for c in criteria),
        "n_criteria": len(criteria),
        "criteria": criteria,
        "tokens_in": agent.get("n_input_tokens") or 0,
        "tokens_out": agent.get("n_output_tokens") or 0,
        "cost": agent.get("cost_usd") or 0.0,
        "steps": steps,
        "memory_steps": memory_steps,
        "minutes": round((_seconds(r.get("agent_execution")) or 0) / 60, 1),
        "error": exc.get("exception_type"),
    }


def load_arm(arm: str, root: Path) -> list[dict]:
    # A trial result.json has a trial_name; job-level result.json files do not.
    trials = []
    for path in sorted(root.rglob("result.json")):
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError:
            continue
        if "trial_name" in data:
            trials.append(load_trial(path, arm))
    return trials


def summarize(trials: list[dict]) -> dict:
    scored = [t["reward"] for t in trials if t["reward"] is not None]
    return {
        "n": len(trials),
        "scored": len(scored),
        "errors": sum(1 for t in trials if t["error"]),
        "reward": mean(scored) if scored else None,
        "all_pass": sum(1 for t in trials if t["all_pass"] == 1),
        "cost": sum(t["cost"] for t in trials),
        "steps": mean(t["steps"] for t in trials) if trials else 0,
        "memory_steps": sum(t["memory_steps"] for t in trials),
    }


def fmt(x, digits=3):
    return "–" if x is None else f"{x:.{digits}f}"


CSS = """
:root{--bg:#fff;--fg:#1a1a1a;--muted:#666;--line:#e3e3e3;--card:#f7f7f7;--good:#1a7f37;--bad:#c62828}
@media (prefers-color-scheme:dark){:root{--bg:#15171a;--fg:#e8e8e8;--muted:#9a9a9a;--line:#2e3136;--card:#1e2125;--good:#4cc26a;--bad:#ff6b6b}}
body{background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,sans-serif;margin:0;padding:24px 16px;max-width:1200px;margin:auto}
h1{font-size:22px;margin:0 0 4px}h2{font-size:17px;margin:28px 0 8px}p.note{color:var(--muted);margin:4px 0}
.cards{display:flex;flex-wrap:wrap;gap:12px}.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px;min-width:200px}
.card b{display:block;font-size:15px;margin-bottom:6px}.card span{display:block;color:var(--muted)}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:600}td.num{text-align:right;font-variant-numeric:tabular-nums}
.good{color:var(--good)}.bad{color:var(--bad)}details summary{cursor:pointer}ul.crit{margin:6px 0;padding-left:18px}ul.crit li{margin:4px 0}
"""


def render(trials: list[dict], arms: list[str]) -> str:
    e = html.escape
    by_arm = {a: [t for t in trials if t["arm"] == a] for a in arms}
    tasks = sorted({t["task"] for t in trials})
    out = [f"<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
           f"<title>Harvey results</title><style>{CSS}</style></head><body>",
           "<h1>Harvey LAB results</h1><p class='note'>Reward is the share of rubric criteria the judge passed. "
           "Mean reward counts scored trials only. Errored trials are counted separately. "
           "The white-collar task has 9 criteria no document supports, so its ceiling is 47/56 (0.839).</p>",
           "<h2>Arms</h2><div class='cards'>"]
    for a in arms:
        s = summarize(by_arm[a])
        out.append(f"<div class='card'><b>{e(a)}</b><span>Mean reward: {fmt(s['reward'])}</span>"
                   f"<span>Trials: {s['n']} ({s['scored']} scored, {s['errors']} errored)</span>"
                   f"<span>All criteria passed: {s['all_pass']}</span><span>Mean agent steps: {s['steps']:.0f}</span>"
                   f"<span>Steps using Cognee: {s['memory_steps']}</span><span>Agent cost: ${s['cost']:.2f}</span></div>")
    out.append("</div><h2>By task</h2><div class='wrap'><table><tr><th>Task</th>")
    out += [f"<th>{e(a)} reward</th><th>{e(a)} n</th>" for a in arms]
    if len(arms) == 2:
        out.append(f"<th>{e(arms[1])} − {e(arms[0])}</th>")
    out.append("</tr>")
    for task in tasks:
        out.append(f"<tr><td>{e(task)}</td>")
        means = []
        for a in arms:
            s = summarize([t for t in by_arm[a] if t["task"] == task])
            means.append(s["reward"])
            out.append(f"<td class='num'>{fmt(s['reward'])}</td><td class='num'>{s['scored']}/{s['n']}</td>")
        if len(arms) == 2:
            d = None if None in means else means[1] - means[0]
            cls = "" if d is None else ("good" if d > 0 else "bad" if d < 0 else "")
            out.append(f"<td class='num {cls}'>{'–' if d is None else f'{d:+.3f}'}</td>")
        out.append("</tr>")
    out.append("</table></div><h2>Trials</h2><div class='wrap'><table><tr><th>Arm</th><th>Task</th><th>Reward</th>"
               "<th>Criteria</th><th>Steps</th><th>Cognee steps</th><th>Minutes</th><th>Tokens in / out</th><th>Cost</th>"
               "<th>Error</th><th>Failed criteria</th></tr>")
    for t in sorted(trials, key=lambda t: (t["task"], t["arm"])):
        failed = [c for c in t["criteria"] if not c["passed"]]
        items = "".join(f"<li><b>{e(c['id'] or '')}</b> {e(c['description'][:300])}<br>"
                        f"<span class='note'>{e(c['reasoning'][:500])}</span></li>" for c in failed)
        crit = f"<details><summary>{len(failed)} failed</summary><ul class='crit'>{items}</ul></details>" if failed else "–"
        out.append(f"<tr><td>{e(t['arm'])}</td><td>{e(t['task'])}<br><span class='note'>{e(t['trial'])}</span></td>"
                   f"<td class='num'>{fmt(t['reward'])}</td><td class='num'>{t['passed']}/{t['n_criteria']}</td>"
                   f"<td class='num'>{t['steps']}</td><td class='num'>{t['memory_steps']}</td><td class='num'>{t['minutes']}</td>"
                   f"<td class='num'>{t['tokens_in']:,} / {t['tokens_out']:,}</td><td class='num'>${t['cost']:.2f}</td>"
                   f"<td class='{'bad' if t['error'] else ''}'>{e(t['error'] or '')}</td><td>{crit}</td></tr>")
    out.append("</table></div></body></html>")
    return "\n".join(out)


def self_test() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        trial = Path(tmp) / "2026-01-01__00-00-00" / "task-a__abc"
        (trial / "verifier").mkdir(parents=True)
        (trial / "agent").mkdir()
        (trial.parent / "result.json").write_text(json.dumps({"id": "job", "stats": {}}))
        (trial / "result.json").write_text(json.dumps({
            "task_name": "org/task-a", "trial_name": "task-a__abc",
            "verifier_result": {"rewards": {"reward": 0.5, "all_pass": 0.0}},
            "agent_result": {"n_input_tokens": 10, "n_output_tokens": 2, "cost_usd": 0.01},
            "agent_execution": {"started_at": "2026-01-01T00:00:00Z", "finished_at": "2026-01-01T00:03:00Z"}}))
        (trial / "verifier" / "reward-details.json").write_text(json.dumps({"memo": {"criteria": [
            {"id": "C-001", "value": 1.0, "description": "d1", "reasoning": "r1"},
            {"id": "C-002", "value": 0.0, "description": "d2", "reasoning": "r2"}]}}))
        (trial / "agent" / "trajectory.json").write_text(json.dumps({"steps": [
            {"tool_calls": [{"function_name": "mcp__cognee__recall"}]}, {"tool_calls": [{"function_name": "bash"}]}]}))
        trials = load_arm("baseline", Path(tmp))
        assert len(trials) == 1, trials
        t = trials[0]
        assert (t["task"], t["reward"], t["passed"], t["n_criteria"]) == ("task-a", 0.5, 1, 2), t
        assert (t["steps"], t["memory_steps"], t["minutes"]) == (2, 1, 3.0), t
        page = render(trials, ["baseline"])
        assert "task-a" in page and "C-002" in page and "C-001" not in page
    print("ok")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("arms", nargs="*", metavar="ARM=DIR")
    p.add_argument("-o", "--out", default="jobs/dashboard.html")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        return self_test()
    if not args.arms:
        p.error("give at least one ARM=DIR")
    pairs = [a.split("=", 1) for a in args.arms]
    trials = [t for arm, d in pairs for t in load_arm(arm, Path(d))]
    if not trials:
        sys.exit("no trial result.json files found")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(render(trials, [arm for arm, _ in pairs]))
    print(f"wrote {args.out}: {len(trials)} trials")


if __name__ == "__main__":
    main()
