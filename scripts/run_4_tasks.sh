#!/usr/bin/env bash
# Runs one arm on 4 of the 8 tasks, picked for many documents, distractor documents and room to improve.
# Usage: [AGENT=sonnet] scripts/run_4_tasks.sh <baseline|cognee> [extra harbor args, e.g. -k 2]
set -euo pipefail
cd "$(dirname "$0")/.."

case "${1:-}" in
	baseline) run=(scripts/run_baseline.sh daytona) ;;
	cognee) run=(scripts/run_cognee.sh) ;;
	*) echo "usage: $0 <baseline|cognee> [harbor args]" >&2; exit 2 ;;
esac
shift

exec "${run[@]}" \
	-i 'white-collar-*' \
	-i 'environmental-esg-*' \
	-i 'energy-natural-resources-*' \
	-i 'contracts-commercial-*' \
	"$@"
