# Cognee memory on Harvey LAB tasks

This repo measures how Cognee graph memory changes an agent's trajectory on long, many-document legal tasks. It is a Track 5 (Company Brain) entry for Agentic AI Hackathon 2.0.

The experiment has two arms. Both run Claude Code on the same 8 Harvey LAB tasks in the Harbor framework, with Luxor sandboxes and AIsa for all model calls.

- `baseline` runs Claude Code with the task documents on disk.
- `cognee` runs the same agent, model and budget. Before the agent starts, the setup step ingests the task documents into a Cognee store inside the sandbox. The agent then gets the Cognee `recall`, `remember`, and `forget` tools over MCP.

This README covers setup only. The code that runs the arms is listed in [Not built yet](#not-built-yet).

## The 8 tasks

The tasks are Harvey LAB tasks published in the Harbor registry as `punitarani/<task>` packages. They were picked for document count, facts that must be joined across documents, distractor documents, and score headroom.

| # | Task directory | Area | Docs | Approx. tokens | Criteria | Prior score |
|---|---|---|---|---|---|---|
| 1 | `white-collar-defense-investigations-compare-federal-grand-jury-subpoena-scope-against-corporate-document-retention-policy` | White collar | 14 | 53k | 56 | M0 0.589 |
| 2 | `environmental-esg-identify-issues-in-environmental-impact-statement` | Environmental | 10 | 61k | 44 | M0 0.636 |
| 3 | `corporate-ma-review-real-estate-diligence` | M&A real estate | 8 | 58k | 60 | Q27 0.883 |
| 4 | `contracts-healthcare-payer-managed-care-contract-first-turn-redline` | Healthcare contracts | 10 | 98k | 59 | M0 0.898 |
| 5 | `energy-natural-resources-draft-markup-of-intercreditor-agreement` | Energy | 6 | 64k | 55 | Q27 0.491 at 60 turns |
| 6 | `insurance-extract-key-terms-from-reinsurance-treaty` | Insurance | 5 | 39k | 73 | Q27 0.808 |
| 7 | `corporate-ma-analyze-transition-services-agreement-markup` | M&A | 5 | 45k | 75 | M0 0.867 |
| 8 | `contracts-commercial-vendor-customer-non-disclosure-agreement-counterparty-paper-review` | Commercial contracts | 8 | 38k | 63 | M0 0.825 |

M0 is plain Codex with gpt-6-luna, one trial. Q27 is Terminus-2 with Qwen3.8-27B, one trial. The token counts are pandoc word counts times 1.3.

Read the scores with these limits in mind:

- Task 1 has 9 criteria that need facts absent from its documents. Score it out of 47 reachable criteria, not 56.
- Tasks 1 and 8 contain distractor documents from another company or another draft. An agent that assigns documents to the wrong matter loses most of the rubric.
- Names such as Pinnacle, Meridian, and Ridgeline appear in several tasks. Each trial must use its own Cognee store, or one task's facts leak into another.
- Two runs of the same agent on task 8 disagreed on 11 of 63 criteria. Run at least 3 trials per arm per task.

## Prerequisites

- macOS with git 2.25 or later and Homebrew
- `uv` 0.13 or later
- Python 3.12
- Claude Code 2.1.78 or later
- An AIsa API key
- A Luxor API key, which starts with `lx_`

## Set up Entire first

Entire links coding-agent sessions to commits. Enable it before you commit any change a coding agent made. Otherwise that commit has no checkpoint.

1. Install the CLI and log in.

	```sh
	brew install --cask entireio/tap/entire
	entire version
	entire login
	```

2. Install the Entire GitHub App on `alexoh2bd/aws-hackathon-agent` from [entire.com](https://entire.com/).
3. Mirror the repo on Entire.

	```sh
	entire repo mirror add
	```

4. In your clone, enable Entire for Claude Code and confirm that the session is tracked.

	```sh
	entire enable --yes --agent claude-code
	entire status --detailed
	```

	`entire enable` adds hooks to `.claude/settings.json` and writes `.entire/settings.json`.

5. After each commit, find its checkpoint.

	```sh
	entire checkpoint list
	entire checkpoint explain <id>
	entire checkpoint explain <id> --full
	```

6. After you push, confirm that the checkpoints reached GitHub.

	```sh
	git ls-remote origin 'refs/entire/checkpoints/*'
	```

The repo is public, and checkpoints include prompts and transcripts. Read `entire checkpoint explain <id> --full` before each push. To opt out of Entire telemetry, set `ENTIRE_TELEMETRY_OPTOUT=1`.

## Download the Harvey tasks

Harbor downloads each task from its registry by package name. No login is needed. Each `task.toml` records its upstream Harvey LAB path in `metadata.lab_task_path`.

1. Install Harbor. See [Set up Harbor](#set-up-harbor).
2. Download the 8 tasks into `tasks/`. Each command prints `Successfully downloaded 1 task(s)`.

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
	```

	The command downloads the `latest` version. To pin a version, append `@<ref>` to the package name.

3. Check the download. The first command prints `8`. The second prints the document count for each task, which should match the table above.

	```sh
	ls tasks | wc -l
	for t in tasks/*; do echo "$(ls "$t/environment/documents" | wc -l) $t"; done
	```

Each task directory has this layout:

```text
task.toml                 # timeouts, verifier env, metadata
instruction.md            # the prompt the agent receives
environment/Dockerfile    # ubuntu:24.04, uv, pandoc, Python 3.12, pandas, openpyxl, markitdown
environment/documents/    # .docx, .xlsx, and .eml inputs, copied to /app/documents
tests/test.sh             # runs extract.py, then harbor-rewardkit 0.1.7
tests/*/quality.toml      # rubric criteria; judge = "openrouter/openai/gpt-5.4"
```

All 8 Dockerfiles are identical. The registry tasks call the judge through OpenRouter, and their `[verifier.env]` passes `OPENROUTER_API_KEY`. See [Set up AIsa](#set-up-aisa) to route the judge through AIsa instead. The agent writes deliverables to `/app`. The judge reads the deliverables as pandoc text, so a `.docx` that pandoc cannot parse scores as missing.

## Set up AIsa

AIsa is the model gateway for the agent, for Cognee, and for the rubric judge. It has an Anthropic endpoint and an OpenAI-compatible endpoint. It has no OpenAI Responses endpoint, so Codex cannot run on it, and the agent is Claude Code.

| Use | Base URL | Auth header |
|---|---|---|
| Claude Code (Anthropic Messages) | `https://api.aisa.one` (no `/v1`) | `x-api-key` |
| Cognee LLM, embeddings, judge (OpenAI format) | `https://api.aisa.one/v1` | `Authorization: Bearer` |

1. Get a key at [aisa.one](https://aisa.one/) and export it.

	```sh
	export AISA_API_KEY=...
	```

2. List the models. Pick a Claude model for the agent, a chat model for Cognee's graph extraction, and an embedding model.

	```sh
	curl -s https://api.aisa.one/v1/models \
		-H "Authorization: Bearer $AISA_API_KEY" | jq -r '.data[].id'
	```

3. Confirm that the judge model is served. This command prints `gpt-5.4`, or nothing if AIsa does not serve it.

	```sh
	curl -s https://api.aisa.one/v1/models \
		-H "Authorization: Bearer $AISA_API_KEY" | jq -r '.data[].id' | grep -x 'gpt-5.4'
	```

4. Send one Anthropic Messages call with the agent model.

	```sh
	curl -s https://api.aisa.one/v1/messages \
		-H "x-api-key: $AISA_API_KEY" \
		-H "anthropic-version: 2023-06-01" \
		-H "content-type: application/json" \
		-d "{\"model\":\"$AISA_AGENT_MODEL\",\"max_tokens\":16,\"messages\":[{\"role\":\"user\",\"content\":\"ping\"}]}"
	```

5. Send one embeddings call. It prints the vector length, which you need for `EMBEDDING_DIMENSIONS`. AIsa's docs disagree on which embedding models exist, so do not skip this step.

	```sh
	curl -s https://api.aisa.one/v1/embeddings \
		-H "Authorization: Bearer $AISA_API_KEY" \
		-H "content-type: application/json" \
		-d "{\"model\":\"$AISA_EMBEDDING_MODEL\",\"input\":\"ping\"}" | jq '.data[0].embedding | length'
	```

The rubric judge runs through `harbor-rewardkit` 0.1.7, which calls LiteLLM. The downloaded rubrics set `judge = "openrouter/openai/gpt-5.4"`. To route the judge through AIsa, the job config sets these values in `verifier.env`. Job-level `verifier.env` overrides the task's `[verifier.env]`.

```yaml
verifier:
  env:
    REWARDKIT_JUDGE: openai/gpt-5.4
    OPENAI_API_KEY: ${AISA_API_KEY}
    OPENAI_BASE_URL: https://api.aisa.one/v1
```

Verify both overrides on the first smoke trial. If `verifier/reward-details.json` shows calls to OpenRouter, `REWARDKIT_JUDGE` was ignored. In that case, rewrite the judge in the downloaded rubrics:

```sh
sed -i '' 's|^judge = "openrouter/openai/gpt-5.4"|judge = "openai/gpt-5.4"|' tasks/*/tests/*/quality.toml
```

If the judge call fails with an OpenAI auth error, LiteLLM ignored `OPENAI_BASE_URL`.

## Set up Luxor

Luxor runs each trial in a microVM sandbox. Harbor has no Luxor environment, so this repo needs a custom one. See [Not built yet](#not-built-yet).

1. Export the key. Set `LUXOR_API_ENDPOINT` only if Luxor gave you a non-default endpoint.

	```sh
	export LUXOR_API_KEY=lx_...
	```

2. Create one sandbox, run a command, and close it. The SDK is `luxor-ai` 1.12.x on PyPI, formerly `tenki`. Verify the import name against the SDK README before you run this.

	```sh
	uv run --with luxor-ai python -c '
	from luxor import Sandbox
	sb = Sandbox.create(cpu_cores=2, memory_mb=4096)
	print(sb.exec("uname -a && python3 --version"))
	sb.close()
	'
	```

The custom environment must reproduce the task Dockerfile. We have not confirmed that Luxor builds from a Dockerfile. If it cannot, the environment starts a sandbox from an Ubuntu 24.04 image, runs the Dockerfile's `apt-get` and `uv pip install` steps with `exec`, and uploads `environment/documents/` to `/app/documents/`.

## Set up Harbor

1. Install Harbor 0.27 or later. The config fields in this README were checked against the 0.27.0 source.

	```sh
	uv tool install --upgrade harbor
	harbor --version
	```

2. Learn the flags the runs use.

	| Flag | Purpose |
	|---|---|
	| `-c configs/<arm>.yaml` | Job config for one arm |
	| `--env-file .env` | Host-side secrets, including the Luxor key |
	| `--dry-run` | Print the resolved model, base URL, and key name without running |
	| `-l 1 -k 1` | Run 1 task with 1 trial, for a smoke test |
	| `-i <task>` | Run only the named task. Globs work. |
	| `-a module:Class` | Use a custom agent class |
	| `-e module:Class` | Use a custom environment class |

Harbor passes environment variables in three scopes. Put each secret in the narrowest scope that works.

- `--env-file` stays in the Harbor process on the host. The Luxor key goes here.
- `agents[].env` in the job config reaches the agent phase only. The Cognee settings go here.
- `verifier.env` in the job config reaches the judge only. The judge's AIsa settings go here.

Each job writes this layout. Open it in a browser with `harbor view jobs`.

```text
jobs/<arm>/<timestamp>/
	result.json                        # metrics per agent, model, and dataset
	<task>__<id>/result.json           # reward, tokens, cost, errors
	<task>__<id>/agent/trajectory.json # every agent step and tool call
	<task>__<id>/verifier/reward.json
	<task>__<id>/verifier/reward-details.json  # pass or fail and judge reasoning per criterion
```

## Set up Cognee in the sandbox

Cognee runs inside each trial's sandbox, not on the host. The `cognee` arm's setup step installs it, ingests `/app/documents`, and starts the Cognee MCP server over stdio. Each trial starts with an empty store, so nothing carries over between tasks or trials.

The setup step installs `cognee` 1.6.x and `cognee-mcp` 0.5.x. Both support Python 3.10 to 3.13, and the task image has Python 3.12.

The setup step writes this file to `/opt/cognee/.env` in the sandbox. Fill in the model names you picked in the AIsa steps.

```sh
LLM_PROVIDER=custom
LLM_MODEL=openai/<AISA_COGNEE_MODEL>      # the openai/ prefix is required
LLM_ENDPOINT=https://api.aisa.one/v1
LLM_API_KEY=${AISA_API_KEY}

EMBEDDING_PROVIDER=openai_compatible
EMBEDDING_MODEL=<AISA_EMBEDDING_MODEL>
EMBEDDING_ENDPOINT=https://api.aisa.one/v1
EMBEDDING_API_KEY=${AISA_API_KEY}         # required; it does not fall back to LLM_API_KEY
EMBEDDING_DIMENSIONS=<length from the embeddings check>

SYSTEM_ROOT_DIRECTORY=/opt/cognee/system  # absolute paths only
DATA_ROOT_DIRECTORY=/opt/cognee/data
COGNEE_LOGS_DIR=/logs/agent/cognee        # Harbor collects /logs/agent
TELEMETRY_DISABLED=1
ENABLE_BACKEND_ACCESS_CONTROL=false
COGNEE_SKIP_CONNECTION_TEST=true          # the connection test can time out at 30 s
```

If the AIsa embeddings check fails, use local embeddings instead. Install `cognee[fastembed]`, then set these values:

```sh
EMBEDDING_PROVIDER=fastembed
EMBEDDING_MODEL=BAAI/bge-small-en-v1.5
EMBEDDING_DIMENSIONS=384
```

The agent reaches Cognee through this MCP server entry in the `cognee` arm's job config:

```yaml
mcp_servers:
  - name: cognee
    transport: stdio
    command: bash
    args: ["-lc", "set -a; . /opt/cognee/.env; exec cognee-mcp --transport stdio"]
```

Claude Code then sees the tools `mcp__cognee__remember`, `mcp__cognee__recall`, and `mcp__cognee__forget`. To also expose `improve`, set `COGNEE_MCP_TOOL_MODE=all`. Verify the `cognee-mcp` console-script name on install. The Cognee README starts the server with `python src/server.py` instead.

Avoid these known problems:

- Set the LLM and the embedding provider together. If you set only the LLM, `remember` fails with `ProviderConfigMismatchError`.
- The store fixes the embedding dimension when it is created. If you change the embedding model, delete the store and ingest again.
- The first Cognee call is slow while the databases initialize. Make one warm-up call in setup.
- If you switch the MCP server to HTTP, set `MCP_ALLOWED_HOSTS`, or the server rejects requests.

To check that Cognee installs and runs before any sandbox work, run the bundled demo on the host. It needs no API key.

```sh
uvx --from cognee cognee-cli demo
```

## Create the .env file

Create `.env` in the repo root with these names. `.env` holds secrets. Never commit it.

```sh
AISA_API_KEY=
LUXOR_API_KEY=
AISA_AGENT_MODEL=        # Claude model id for the agent
AISA_COGNEE_MODEL=       # chat model for Cognee graph extraction
AISA_EMBEDDING_MODEL=    # embedding model for Cognee
```

## Not built yet

These files are the next step. None of them exists yet.

| File | What it does |
|---|---|
| `harvey_cognee/luxor_env.py` | `LuxorEnvironment`, a Harbor `BaseEnvironment` subclass modelled on `harbor/src/harbor/environments/runloop.py` |
| `harvey_cognee/cognee_agent.py` | `CogneeClaudeCode`, a `ClaudeCode` subclass whose setup installs Cognee, writes `/opt/cognee/.env`, and runs the ingest script. It follows `LedgerMixin` in `evalLab/procmem/harbor_agents.py`. |
| `harvey_cognee/cognee_ingest.py` | Converts each document with markitdown and stores it with `cognee.remember`, prefixed with `Source: <filename>` |
| `prompts/cognee-arm.md` | Tells the agent the documents are in Cognee and describes the tools |
| `configs/baseline.yaml`, `configs/cognee.yaml` | One job config per arm with identical budgets |
| `scripts/summarize.py` | Prints per task and arm: reward, all-pass, tokens, turns, and the count of `mcp__cognee__*` calls |

Each arm gets its own job config for two reasons. Harbor applies `extra_instruction_paths` to every agent in a job. It also groups metrics by agent name.

Once those files exist, a full run has three stages:

```sh
harbor run -c configs/cognee.yaml --env-file .env --dry-run
harbor run -c configs/baseline.yaml --env-file .env -l 1 -k 1
harbor run -c configs/cognee.yaml --env-file .env -l 1 -k 1
harbor run -c configs/baseline.yaml --env-file .env
harbor run -c configs/cognee.yaml --env-file .env
```

The full run is 8 tasks times 3 trials times 2 arms, or 48 trials.
