#!/usr/bin/env bash
# Cognee arm: the Daytona baseline run plus a pre-filled Cognee store the agent queries with cognee-cli.
# Usage: [AGENT=sonnet] scripts/run_cognee.sh [extra harbor args, e.g. -i <task> -k 1 -n 1]
set -euo pipefail
cd "$(dirname "$0")/.."

case "${AGENT:-qwen}" in
	qwen) agent_args=(-a cognee_agent:CogneeTerminus2 -o jobs/cognee-daytona) ;;
	sonnet) agent_args=(-a cognee_agent:CogneeClaudeCode -o jobs/cognee-daytona-sonnet) ;;
	*) echo "AGENT must be qwen or sonnet" >&2; exit 2 ;;
esac

# Loading the documents happens in agent setup, so its 6-minute limit is raised to 30.
exec scripts/run_baseline.sh daytona \
	"${agent_args[@]}" \
	--agent-setup-timeout-multiplier 5 \
	--extra-instruction 'The documents in /app/documents are also loaded in a Cognee knowledge graph, dataset "matter". Use it to find and cross-check facts across documents: `cognee-cli recall "<question>" -d matter -f simple 2>/dev/null` (allow up to 60 seconds). Save your own findings with `cognee-cli remember "<note>" -d matter 2>/dev/null` (allow up to 3 minutes). Run one cognee-cli command at a time.' \
	--ae LLM_PROVIDER=custom \
	--ae LLM_MODEL=openrouter/qwen/qwen3.8-27b \
	--ae LLM_ENDPOINT=https://openrouter.ai/api/v1 \
	--ae 'LLM_API_KEY=${OPENROUTER_API_KEY}' \
	--ae EMBEDDING_PROVIDER=openai_compatible \
	--ae EMBEDDING_MODEL=openai/text-embedding-3-small \
	--ae EMBEDDING_ENDPOINT=https://openrouter.ai/api/v1 \
	--ae 'EMBEDDING_API_KEY=${OPENROUTER_API_KEY}' \
	--ae EMBEDDING_DIMENSIONS=1536 \
	--ae SYSTEM_ROOT_DIRECTORY=/opt/cognee/system \
	--ae DATA_ROOT_DIRECTORY=/opt/cognee/data \
	--ae COGNEE_LOGS_DIR=/logs/agent/cognee \
	--ae TELEMETRY_DISABLED=1 \
	--ae ENABLE_BACKEND_ACCESS_CONTROL=false \
	--ae COGNEE_SKIP_CONNECTION_TEST=true \
	"$@"
