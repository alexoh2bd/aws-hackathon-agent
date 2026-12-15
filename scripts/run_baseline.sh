#!/usr/bin/env bash
# Baseline arm (no Cognee): Terminus-2 with Qwen3.8-27B on OpenRouter.
# The rubric judge uses the tasks' default, openrouter/openai/gpt-5.4, with the same OPENROUTER_API_KEY.
# Usage: scripts/run_baseline.sh <daytona|luxor> [extra harbor args, e.g. -i <task> -k 1 -n 1]
set -euo pipefail
cd "$(dirname "$0")/.."

case "${1:-}" in
	daytona) env_args=(-e daytona) ;;
	luxor) env_args=(-e luxor_sandbox:LuxorEnvironment --ek cpu_cores=4 --ek memory_mb=8192) ;;
	*) echo "usage: $0 <daytona|luxor> [harbor args]" >&2; exit 2 ;;
esac
backend=$1
shift

export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"

# 120 turns and the full 60-minute agent limit: at 60 turns, several of these tasks stopped before
# writing all deliverables in earlier Qwen3.8-27B runs.
exec harbor run -y -p tasks \
	-a terminus-2 -m openrouter/qwen/qwen3.8-27b \
	--ak max_turns=120 \
	--agent-timeout-multiplier 1.0 \
	"${env_args[@]}" \
	--retry-include EnvironmentStartTimeoutError -r 2 \
	--env-file .env \
	-o "jobs/baseline-$backend" \
	-k 1 -n 2 \
	"$@"
