"""Harbor agents with a per-trial Cognee store, filled from /app/documents before the agent starts.

Terminus-2 has no MCP client, so both agents use Cognee through `cognee-cli` in their shell.
"""

from harbor.agents.installed.claude_code import ClaudeCode
from harbor.agents.terminus_2.terminus_2 import Terminus2

# docx goes through pandoc: the task image's markitdown has no docx support, and
# --track-changes=all keeps the redlines that two of the tasks are about.
SETUP = r"""set -e
mkdir -p /opt/cognee/docs /logs/agent
exec > /logs/agent/cognee-setup.log 2>&1
uv venv -q --python 3.12 /opt/cognee/venv
uv pip install -q --python /opt/cognee/venv/bin/python cognee==1.6.13
# Snyk flags these (fastembed only pulls in loguru and pillow) and this setup never uses them. Cognee pins gunicorn below the fixed 27.0.0.
uv pip uninstall -q --python /opt/cognee/venv/bin/python gunicorn fastembed loguru pillow setuptools
ln -sf /opt/cognee/venv/bin/cognee-cli /usr/local/bin/cognee-cli
cd /app/documents
for f in *; do
  { echo "Source: $f"; echo
    case "$f" in
      *.docx) pandoc "$f" -t markdown --wrap=none --track-changes=all ;;
      *) markitdown "$f" ;;
    esac; } > "/opt/cognee/docs/$f.md"
done
cognee-cli remember /opt/cognee/docs/*.md -d matter
"""


class CogneeSetup:
    async def setup(self, environment):
        result = await environment.exec(SETUP, user="root")
        if result.return_code != 0:
            raise RuntimeError(
                f"Cognee setup failed ({result.return_code}); see agent/cognee-setup.log"
            )
        await super().setup(environment)


class CogneeTerminus2(CogneeSetup, Terminus2):
    pass


class CogneeClaudeCode(CogneeSetup, ClaudeCode):
    pass
