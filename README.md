# Cognee memory on Harvey LAB tasks

This repo measures how Cognee graph memory changes an agent's trajectory on long, many-document Harvey LAB legal tasks. Trials run in Daytona sandboxes. OpenRouter serves the agent model, Cognee's models, and the rubric judge.

The experiment has two arms:

- `baseline` gives the agent the task documents on disk.
- `cognee` gives the agent the same documents, plus a Cognee store that already contains them.

Each arm runs with either of two agents. Set `AGENT` to pick one.

| `AGENT` | Agent | Model |
|---|---|---|
| `qwen` (default) | Terminus-2 | `qwen/qwen3.8-27b` |
| `sonnet` | Claude Code | `anthropic/claude-sonnet-5.5` |

## Prerequisites

- `uv`
- An OpenRouter API key from [openrouter.ai](https://openrouter.ai/)
- A Daytona API key from [daytona.io](https://www.daytona.io/)

## Set up

1. Install Harbor with the Daytona SDK. Harbor 0.22 cannot import Daytona SDK 1.0 or later, so pin it below 1.0.

	```sh
	uv tool install --force 'harbor[daytona]==0.22.0' --with 'daytona<1' --with luxor-ai
	```

2. Create `.env` in the repo root with your two keys. Never commit `.env`.

	```sh
	OPENROUTER_API_KEY=...
	DAYTONA_API_KEY=...
	```

3. Download the 8 tasks from the Harbor registry into `tasks/`.

	```sh
	mkdir -p tasks
	for t in \
		white-collar-defense-investigations-compare-federal-grand-jury-subpoena-scope-against-corporate-document-retention-policy \
		environmental-esg-identify-issues-in-environmental-impact-statement \
		corporate-ma-review-real-estate-diligence \
		contracts-healthcare-payer-managed-care-contract-first-turn-redline \
		energy-natural-resources-draft-markup-of-intercreditor-agreement \
		insurance-extract-key-terms-from-reinsurance-treaty \
		corporate-ma-analyze-transition-services-agreement-markup \
		contracts-commercial-vendor-customer-non-disclosure-agreement-counterparty-paper-review
	do
		harbor download "punitarani/$t" -o tasks
	done
	ls tasks | wc -l   # prints 8
	```

## Run the baseline

`scripts/run_baseline.sh` runs every task in `tasks/`, with 1 trial per task and 2 trials at a time. Each trial gets up to 120 agent turns and 60 minutes. The judge is `openai/gpt-5.4`.

1. Run one task first, to check that the setup works.

	```sh
	scripts/run_baseline.sh daytona -i 'contracts-commercial-*' -n 1
	```

2. Run all 8 tasks.

	```sh
	scripts/run_baseline.sh daytona
	```

To use Claude Code, put `AGENT=sonnet` in front of the command.

```sh
AGENT=sonnet scripts/run_baseline.sh daytona -i 'contracts-commercial-*' -n 1
```

Arguments after `daytona` pass through to `harbor run`. Use `-i <task>` to pick tasks, `-k` to set trials per task, and `-n` to set how many trials run at once. Put quotes around a task pattern that contains `*`.

## Run the Cognee arm

`scripts/run_cognee.sh` calls `run_baseline.sh`, so both arms use the same model, limits, and judge. It takes the same `AGENT` setting and `harbor run` arguments, without `daytona`.

```sh
scripts/run_cognee.sh -i 'contracts-commercial-*' -n 1
AGENT=sonnet scripts/run_cognee.sh -i 'contracts-commercial-*' -n 1
```

Before the agent starts, `cognee_agent.py` installs Cognee in the sandbox, converts `/app/documents` to text, and loads the text into the Cognee dataset `matter`. Loading the 8 documents of the `contracts-commercial` task takes more than 6 minutes. The setup limit is 30 minutes. If loading fails, the trial stops with an error and the agent does not run.

The agent queries the store from its shell with `cognee-cli recall` and saves notes with `cognee-cli remember`. Terminus-2 cannot use MCP servers, so both agents use the command line. Cognee uses `qwen/qwen3.8-27b` to build the graph and `openai/text-embedding-3-small` for embeddings, whichever agent you pick.

Each trial has its own store inside its sandbox. Names such as Meridian and Pinnacle appear in several tasks, so a shared store would leak facts between tasks.

## Run 4 of the 8 tasks

`scripts/run_4_tasks.sh` runs one arm on the white-collar, environmental, energy, and `contracts-commercial` tasks.

```sh
scripts/run_4_tasks.sh baseline
scripts/run_4_tasks.sh cognee
```

`AGENT=sonnet` and extra `harbor run` arguments work here too.

## Stay within the Daytona limits

- A Daytona Tier 1 account allows 10 GB of memory in total, and each trial uses 4 GB. Run at most 2 trials at once, counted across all jobs.
- Do not stop a sandbox on the Daytona website during a run. Daytona deletes the stopped sandbox, and its trial fails with `DaytonaNotFoundError`. To cancel a run, press Ctrl-C in its terminal.
- Tier 1 and Tier 2 sandboxes reach only the hosts that Daytona allows. OpenRouter is allowed.

In the Cognee arm and in every `sonnet` run, the OpenRouter key is set inside the sandbox, where the agent can read it. Check the files in `jobs/` for the key before you share them.

## Read the results

Each run writes to a timestamped folder.

| Arm | `qwen` | `sonnet` |
|---|---|---|
| `baseline` | `jobs/baseline-daytona/<timestamp>/` | `jobs/baseline-daytona-sonnet/<timestamp>/` |
| `cognee` | `jobs/cognee-daytona/<timestamp>/` | `jobs/cognee-daytona-sonnet/<timestamp>/` |

Each folder has this layout:

```text
result.json                           # mean reward for the whole job
<task>__<id>/result.json              # one trial's reward, tokens, and errors
<task>__<id>/agent/trajectory.json    # every agent step and tool call
<task>__<id>/agent/cognee-setup.log   # Cognee install and document loading (cognee arm only)
<task>__<id>/verifier/reward-details.json   # pass or fail per rubric criterion, with the judge's reasoning
```

To build a results dashboard, run `scripts/dashboard.py`. Pass one `ARM=DIR` pair per arm; every trial under `DIR` counts toward that arm. Point it at a single run's folder so earlier failed runs are left out.

```sh
python3 scripts/dashboard.py baseline=jobs/baseline-daytona/<timestamp> -o jobs/dashboard.html
open jobs/dashboard.html
```

Compare arms that used the same agent. With two arms, the "By task" table adds a column for the second arm's reward minus the first's.

```sh
python3 scripts/dashboard.py baseline=jobs/baseline-daytona/<timestamp> cognee=jobs/cognee-daytona/<timestamp>
```

The dashboard shows the following:

- One card per arm, with mean reward, scored and errored trials, mean agent steps, steps that used Cognee, and agent cost
- A table by task, with each arm's mean reward
- A table by trial, with criteria passed, steps, minutes, tokens, cost, the error type, and the failed criteria with the judge's reasoning

The page includes rubric text and judge reasoning, so keep it local. To step through single trajectories, run `harbor view jobs`.

The white-collar task has 9 rubric criteria that need facts the task documents do not contain. Score it out of 47 reachable criteria, not 56.
