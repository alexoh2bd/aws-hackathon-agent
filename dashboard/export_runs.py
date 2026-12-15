"""Export Harbor trial folders into dashboard/data.js for the demo dashboard.

    python3 dashboard/export_runs.py baseline=jobs/baseline-daytona-sonnet cognee=jobs/cognee-daytona-sonnet
    python3 dashboard/export_runs.py --task 'contracts-commercial-*' baseline=... cognee=...
    python3 dashboard/export_runs.py --allow-ungraded --keep-existing baseline=... cognee=...

Each ARM=DIR pair names an arm and a folder that holds Harbor job runs. For every task found (or
only those matching --task), the newest graded trial of each arm is exported. With --allow-ungraded,
a task/arm that has no graded trial falls back to its newest trial whose agent finished (it is
exported with no score). With --keep-existing, runs already in the output file are kept for any
task/arm this export does not cover. The output keeps numbers, tool names, rubric
results and the judge's reasoning; it never copies transcripts, tool arguments or tool output,
and it refuses to write if anything that looks like an API key slipped through.
Standard library only. Writes a .js file (window.RUNS = ...) so index.html works from file://.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from datetime import datetime
from pathlib import Path

PHASES = [
    ("environment_setup", "Starting sandbox"),
    ("agent_setup", "Installing agent"),
    ("agent_execution", "Agent working"),
    ("verifier", "Grading"),
]
KEY_PATTERN = re.compile(r"sk-or-v1-|sk-ant-|sk-aisa-|dtn_[A-Za-z0-9]{8}|lx_[A-Za-z0-9]{8}")
COGNEE_CMD = re.compile(r"cognee-cli\s+(recall|remember|forget|improve|search)")


def ts(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def span_seconds(span: dict | None) -> float:
    if not span:
        return 0.0
    start, end = ts(span.get("started_at")), ts(span.get("finished_at"))
    return (end - start).total_seconds() if start and end else 0.0


def load_steps(trajectory: Path, agent_start: datetime | None) -> list[dict]:
    if not trajectory.is_file():
        return []
    steps, prev = [], agent_start
    for step in json.loads(trajectory.read_text()).get("steps", []):
        if step.get("source") != "agent":
            continue
        when = ts(step.get("timestamp"))
        metrics = step.get("metrics") or {}
        extra = metrics.get("extra") or {}
        calls = step.get("tool_calls") or []
        cognee = []
        for call in calls:
            for match in COGNEE_CMD.finditer(json.dumps(call.get("arguments") or "")):
                cognee.append(match.group(1))
        steps.append({
            "t": round((when - agent_start).total_seconds(), 2) if when and agent_start else None,
            "dt": round((when - prev).total_seconds(), 2) if when and prev else None,
            "prompt_tokens": metrics.get("prompt_tokens") or 0,
            "completion_tokens": metrics.get("completion_tokens") or 0,
            "cached_tokens": metrics.get("cached_tokens") or 0,
            "thinking_tokens": ((extra.get("output_tokens_details") or {}).get("thinking_tokens")) or 0,
            "cost": metrics.get("cost_usd") or 0.0,
            "tools": [c.get("function_name") for c in calls],
            "cognee": cognee,
        })
        prev = when or prev
    return steps


def load_trial(result_path: Path, arm: str) -> dict:
    r = json.loads(result_path.read_text())
    trial_dir = result_path.parent
    rewards = (r.get("verifier_result") or {}).get("rewards") or {}
    agent = r.get("agent_result") or {}
    criteria = []
    details = trial_dir / "verifier" / "reward-details.json"
    if details.is_file():
        for rubric, body in json.loads(details.read_text()).items():
            if not isinstance(body, dict):
                continue
            for c in body.get("criteria", []):
                criteria.append({
                    "rubric": rubric,
                    "id": c.get("id"),
                    "passed": (c.get("value") or 0) >= 1,
                    "description": c.get("description", ""),
                    "reasoning": c.get("reasoning", ""),
                })
    agent_start = ts((r.get("agent_execution") or {}).get("started_at"))
    steps = load_steps(trial_dir / "agent" / "trajectory.json", agent_start)
    exc = r.get("exception_info") or {}
    cognee_calls = [cmd for s in steps for cmd in s["cognee"]]
    return {
        "arm": arm,
        "task": r["task_name"].split("/")[-1],
        "trial": r["trial_name"],
        "agent": (r.get("agent_info") or {}).get("name"),
        "model": ((r.get("config") or {}).get("agent") or {}).get("model_name"),
        "started_at": r.get("started_at"),
        "reward": rewards.get("reward"),
        "all_pass": rewards.get("all_pass"),
        "passed": sum(c["passed"] for c in criteria),
        "n_criteria": len(criteria),
        "phases": [{"key": k, "label": label, "seconds": round(span_seconds(r.get(k)), 1)} for k, label in PHASES],
        "tokens_in": agent.get("n_input_tokens") or 0,
        "tokens_cached": agent.get("n_cache_tokens") or 0,
        "tokens_out": agent.get("n_output_tokens") or 0,
        "thinking_tokens": sum(s["thinking_tokens"] for s in steps),
        "cost": agent.get("cost_usd") or 0.0,
        "turns": len(steps),
        "cognee_recall": cognee_calls.count("recall") + cognee_calls.count("search"),
        "cognee_remember": cognee_calls.count("remember"),
        "error": exc.get("exception_type"),
        "steps": steps,
        "criteria": criteria,
    }


def newest_trials(root: Path, task_glob: str, allow_ungraded: bool = False) -> dict[str, Path]:
    """Newest graded trial per task under root, keyed by task name.

    With allow_ungraded, a task with no graded trial gets its newest trial that has an agent
    trajectory instead (the agent ran, grading did not finish).
    """
    graded: dict[str, tuple[str, Path]] = {}
    ungraded: dict[str, tuple[str, Path]] = {}
    for path in root.rglob("result.json"):
        if "__" not in path.parent.name:
            continue
        data = json.loads(path.read_text())
        task = (data.get("task_name") or "").split("/")[-1]
        if not fnmatch.fnmatch(task, task_glob):
            continue
        if (data.get("verifier_result") or {}).get("rewards"):
            best = graded
        elif allow_ungraded and (path.parent / "agent" / "trajectory.json").is_file():
            best = ungraded
        else:
            continue
        key = data.get("started_at") or ""
        if task not in best or key > best[task][0]:
            best[task] = (key, path)
    merged = {**ungraded, **graded}
    return {task: path for task, (_, path) in merged.items()}


def existing_runs(output: Path) -> list[dict]:
    """Runs already written to a data.js file, or [] if there is none."""
    if not output.is_file():
        return []
    text = output.read_text().strip()
    prefix = "window.RUNS = "
    if not text.startswith(prefix):
        sys.exit(f"--keep-existing: {output} does not start with {prefix!r}")
    return json.loads(text[len(prefix):].rstrip(";")).get("runs", [])


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("arms", nargs="+", help="ARM=DIR pairs, e.g. baseline=jobs/baseline-daytona-sonnet")
    p.add_argument("--task", default="*", help="task name or glob, e.g. 'contracts-commercial-*' (default: all)")
    p.add_argument("-o", "--output", default=str(Path(__file__).with_name("data.js")))
    p.add_argument("--allow-ungraded", action="store_true",
                   help="if a task/arm has no graded trial, export its newest trial whose agent finished, unscored")
    p.add_argument("--keep-existing", action="store_true",
                   help="keep runs already in the output file for task/arm pairs this export does not cover")
    args = p.parse_args()

    runs = []
    for pair in args.arms:
        arm, _, folder = pair.partition("=")
        found = newest_trials(Path(folder), args.task, args.allow_ungraded)
        if not found:
            print(f"{arm}: no {'' if args.allow_ungraded else 'graded '}trial matching {args.task!r} under {folder}",
                  file=sys.stderr)
        for task, path in sorted(found.items()):
            run = load_trial(path, arm)
            runs.append(run)
            note = "" if run["reward"] is not None else f" (not graded: {run['error'] or 'no reward'})"
            print(f"{arm}: {task} <- {path.parent}{note}", file=sys.stderr)
    if not runs:
        sys.exit("nothing to export")
    if args.keep_existing:
        covered = {(r["task"], r["arm"]) for r in runs}
        kept = [r for r in existing_runs(Path(args.output)) if (r["task"], r["arm"]) not in covered]
        for r in kept:
            print(f"{r['arm']}: {r['task']} kept from {args.output}", file=sys.stderr)
        runs = runs + kept

    payload = json.dumps({"exported_at": datetime.now().astimezone().isoformat(timespec="seconds"), "runs": runs}, indent=1)
    if KEY_PATTERN.search(payload):
        sys.exit("refusing to write: the export contains something that looks like an API key")
    Path(args.output).write_text(f"window.RUNS = {payload};\n")
    print(f"wrote {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
