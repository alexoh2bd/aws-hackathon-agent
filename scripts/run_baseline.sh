#!/usr/bin/env bash
# Baseline arm (no Cognee): Claude Code on AIsa, judged by gpt-5.4 on AIsa.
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

# The registry tasks require OPENROUTER_API_KEY, but REWARDKIT_JUDGE sends the judge to AIsa instead.
export OPENROUTER_API_KEY="${OPENROUTER_API_KEY:-unused}"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"

exec harbor run -y -p tasks \
	-a claude-code -m anthropic/claude-sonnet-5-5 \
	"${env_args[@]}" \
	--ae 'ANTHROPIC_API_KEY=${AISA_API_KEY}' \
	--ae ANTHROPIC_BASE_URL=https://api.aisa.one \
	--ve REWARDKIT_JUDGE=openai/gpt-5.4 \
	--ve 'OPENAI_API_KEY=${AISA_API_KEY}' \
	--ve OPENAI_BASE_URL=https://api.aisa.one/v1 \
	--env-file .env \
	-o "jobs/baseline-$backend" \
	-k 2 -n 2 \
	"$@"
