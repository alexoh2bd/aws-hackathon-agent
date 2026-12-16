#!/usr/bin/env bash
# One task with Claude Code and only the document being edited on disk. The others are removed.
#   cognee: the removed documents are in Cognee, so the agent must use the recall tool.
#   none: the removed documents are not available, which gives the score without memory.
# TASK picks the task: nda (default) or healthcare.
# Usage: [AGENT=haiku] [TASK=healthcare] scripts/run_memory_test.sh <cognee|none> [extra harbor args]
set -euo pipefail
cd "$(dirname "$0")/.."

export AGENT=${AGENT:-sonnet}
case "$AGENT" in
	sonnet) suffix= ;;
	haiku) suffix=-haiku ;;
	*) echo "AGENT must be sonnet or haiku" >&2; exit 2 ;;
esac
case "${TASK:-nda}" in
	nda) task='contracts-commercial-*' keep=calyx-draft-nda.docx ;;
	healthcare) task='contracts-healthcare-*' keep=meridianshield-first-markup-payer-managed-care-agreement.docx ;;
	*) echo "TASK must be nda or healthcare" >&2; exit 2 ;;
esac
args=(-i "$task" -k 1 -n 1 --ae "KEEP_DOC=$keep")

arm=${1:-}
shift || true
case "$arm" in
	cognee)
		exec scripts/run_cognee.sh "${args[@]}" -o "jobs/memory-test-cognee$suffix" \
			--extra-instruction "Only $keep is still in /app/documents. The other matter documents were removed after loading and are available only through Cognee." \
			"$@"
		;;
	none)
		exec scripts/run_baseline.sh daytona "${args[@]}" -a cognee_agent:HideDocsClaudeCode -o "jobs/memory-test-none$suffix" \
			--extra-instruction "Only $keep is in /app/documents. The other matter documents are not available. Complete the deliverables as well as you can without them." \
			"$@"
		;;
	*) echo "usage: $0 <cognee|none> [harbor args]" >&2; exit 2 ;;
esac
