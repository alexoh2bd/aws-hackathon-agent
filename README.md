# Cognee memory on Harvey LAB tasks

This repo measures how Cognee graph memory changes an agent's trajectory on long, many-document Harvey LAB legal tasks. Trials run in Daytona sandboxes. Anthropic serves Claude Code and Cognee's LLM directly. OpenRouter serves the Qwen agent, Cognee's embeddings, and the rubric judge.

The experiment has two arms:

- `baseline` gives the agent the task documents on disk.
- `cognee` gives the agent the same documents, plus a Cognee store that already contains them.

Each arm runs with any of three agents. Set `AGENT` to pick one.

| `AGENT` | Agent | Model |
|---|---|---|
| `qwen` (default) | Terminus-2 | `qwen/qwen3.8-27b` |
| `sonnet` | Claude Code | `claude-sonnet-5-5` |
| `haiku` | Claude Code | `claude-haiku-5-5` |

## Results

Each row is one trial of Claude Code with Claude Sonnet 5.5. "Draft only" means that the agent has only the document it must edit on disk. See [Test Cognee without the documents on disk](#test-cognee-without-the-documents-on-disk).

| Task | Documents on disk | Cognee | Score | Criteria passed | `recall` calls | Trial files |
|---|---|---|---|---|---|---|
| NDA | All 8 | No | 0.889 | 56 of 63 | | [nda-all-documents](public_jobs/nda-all-documents) |
| NDA | Draft only | No | 0.254 | 16 of 63 | | [nda-draft-only](public_jobs/nda-draft-only) |
| NDA | Draft only | Yes | 0.841 | 53 of 63 | 1 | [nda-draft-only-cognee](public_jobs/nda-draft-only-cognee) |
| Healthcare | All 10 | No | 0.966 | 57 of 59 | | [healthcare-all-documents](public_jobs/healthcare-all-documents) |
| Healthcare | Draft only | Yes | 1.000 | 59 of 59 | 2 | [healthcare-draft-only-cognee](public_jobs/healthcare-draft-only-cognee) |

On the NDA task, Cognee recovers most of the score that the agent loses without the documents. The gaps between the Cognee rows and the "All" rows are too small to call with one trial each.

These runs do not show that Cognee finds the right facts. In both Cognee trials, the first `recall` asked for 40 passages and returned nearly all the text of every document. A fairer test needs smaller passages and a lower limit on passages per call.

The first NDA row reached Claude Sonnet 5.5 through OpenRouter. The other rows used the Anthropic API.

## Prerequisites

- `uv`
- An OpenRouter API key from [openrouter.ai](https://openrouter.ai/)
- An Anthropic API key for Claude Code and the Cognee arm
- A Daytona API key from [daytona.io](https://www.daytona.io/)

## Set up

1. Install Harbor with the Daytona SDK. Harbor 0.22 cannot import Daytona SDK 1.0 or later, so pin it below 1.0.

	```sh
	uv tool install --force 'harbor[daytona]==0.22.0' --with 'daytona<1' --with luxor-ai
	```

2. Create `.env` in the repo root with your API keys. Add the Anthropic key for Claude Code and Cognee runs. Never commit `.env`.

	```sh
	OPENROUTER_API_KEY=...
	ANTHROPIC_API_KEY=...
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

To use Claude Code, put `AGENT=sonnet` or `AGENT=haiku` in front of the command.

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

Before the agent starts, `cognee_agent.py` installs Cognee in the sandbox, converts `/app/documents` to text, and loads the text into the Cognee dataset `matter`. Setup took 4.6 minutes for the 8 NDA documents and 5.4 minutes for the 10 healthcare documents. The setup limit is 30 minutes. If loading fails, the trial stops with an error and the agent does not run.

How the agent reaches the store depends on the agent:

- Claude Code uses Cognee's MCP server, which `cognee.mcp.json` configures. The agent gets `recall` and `remember` as tools. `MCP_CONNECTION_NONBLOCKING=0` makes Claude Code wait for the server. Without that setting, Claude Code starts before the server is ready, and the Cognee tools are missing from its first tool list.
- Terminus-2 has no MCP client, so it runs `cognee-cli recall` and `cognee-cli remember` in its shell.

`cognee_agent.py` installs `cognee-mcp` without its declared dependencies. Those dependencies include `torch`, whose GPU libraries fill the 10 GB disk of the sandbox.

Cognee uses `claude-sonnet-5-5` to build the graph and `openai/text-embedding-3-small` for embeddings, whichever agent you pick.

Each trial has its own store inside its sandbox. Names such as Meridian and Pinnacle appear in several tasks, so a shared store would leak facts between tasks.

## Test Cognee without the documents on disk

With every document on disk, the agent can ignore Cognee. In our first NDA trial with Sonnet, it never called Cognee. `scripts/run_memory_test.sh` removes that option. It leaves the document that the agent must edit in `/app/documents` and deletes the others before the agent starts.

| Arm | Where the other documents are |
|---|---|
| `cognee` | Only in the Cognee store |
| `none` | Nowhere, which gives the score without memory |

```sh
scripts/run_memory_test.sh cognee
scripts/run_memory_test.sh none
TASK=healthcare scripts/run_memory_test.sh cognee
```

`TASK` is `nda` (default) or `healthcare`. `AGENT` is `sonnet` (default) or `haiku`. To add a task, add its name pattern and the file to keep to the `case` block in the script.

The script passes the file name to the sandbox as `KEEP_DOC`. `cognee_agent.py` loads every document into Cognee first. It then deletes the other documents, the converted text, and the plain-text copies that Cognee keeps. If the kept file does not exist, the trial stops with an error and deletes nothing.

## Run 4 of the 8 tasks

`scripts/run_4_tasks.sh` runs one arm on the white-collar, environmental, energy, and `contracts-commercial` tasks.

```sh
scripts/run_4_tasks.sh baseline
scripts/run_4_tasks.sh cognee
```

`AGENT` and extra `harbor run` arguments work here too.

## Stay within the Daytona limits

- A Daytona Tier 1 account allows 10 GB of memory in total, and each trial uses 4 GB. Run at most 2 trials at once, counted across all jobs.
- Do not stop a sandbox on the Daytona website during a run. Daytona deletes the stopped sandbox, and its trial fails with `DaytonaNotFoundError`. To cancel a run, press Ctrl-C in its terminal.
- Tier 1 and Tier 2 sandboxes reach only the hosts that Daytona allows. OpenRouter is allowed. Claude Code and Cognee runs also require access to `api.anthropic.com`.

The Cognee arm passes both API keys to the sandbox. Claude Code baseline runs pass the Anthropic key. Check the files in `jobs/` for API keys before you share them.

## Read the results

Each run writes to a timestamped folder.

| Arm | `qwen` | `sonnet` |
|---|---|---|
| `baseline` | `jobs/baseline-daytona/<timestamp>/` | `jobs/baseline-daytona-sonnet/<timestamp>/` |
| `cognee` | `jobs/cognee-daytona/<timestamp>/` | `jobs/cognee-daytona-sonnet/<timestamp>/` |

Haiku runs use the Sonnet folder names with `haiku` in place of `sonnet`. The memory test writes to `jobs/memory-test-cognee/` and `jobs/memory-test-none/`, with `-haiku` added to the name for Haiku.

`jobs/` is not in git. `public_jobs/` holds copies of the five trials in [Results](#results), without Claude Code's session files and raw logs. The trials contain text from [Harvey LAB](https://github.com/harveyai/harvey-labs), which has an MIT license. To browse the trials, run `harbor view public_jobs`.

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
