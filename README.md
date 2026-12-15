# Cognee memory on Harvey LAB tasks

This repo measures how Cognee graph memory changes an agent's trajectory on long, many-document Harvey LAB legal tasks. This README covers the baseline arm only: the Terminus-2 agent with Qwen3.8-27B and no Cognee, running in Daytona sandboxes. OpenRouter serves both the agent model and the rubric judge.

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

`scripts/run_baseline.sh` runs Terminus-2 with `qwen/qwen3.8-27b` on every task in `tasks/`, with 1 trial per task and 2 trials at a time. Each trial gets up to 120 agent turns and 60 minutes. The judge is `openai/gpt-5.4`. Both models are called through OpenRouter.

1. Run one task with one trial first, to check that the setup works.

	```sh
	scripts/run_baseline.sh daytona -i corporate-ma-review-real-estate-diligence -k 1 -n 1
	```

2. Run all 8 tasks.

	```sh
	scripts/run_baseline.sh daytona
	```

Arguments after `daytona` pass through to `harbor run`. Use `-i <task>` to pick tasks, `-k` to set trials per task, and `-n` to set how many trials run at once.

## Read the results

Each run writes to `jobs/baseline-daytona/<timestamp>/`.

```text
result.json                           # mean reward for the whole job
<task>__<id>/result.json              # one trial's reward, tokens, and errors
<task>__<id>/agent/trajectory.json    # every agent step and tool call
<task>__<id>/verifier/reward-details.json   # pass or fail per rubric criterion, with the judge's reasoning
```

To browse the trajectories in a web viewer, run `harbor view jobs`.

The white-collar task has 9 rubric criteria that need facts the task documents do not contain. Score it out of 47 reachable criteria, not 56.
