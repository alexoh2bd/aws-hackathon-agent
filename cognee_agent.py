"""Harbor agents with a per-trial Cognee store, filled from /app/documents before the agent starts.

Claude Code uses Cognee through its MCP server. Terminus-2 has no MCP client, so it uses `cognee-cli`.
"""

from harbor.agents.installed.claude_code import ClaudeCode
from harbor.agents.terminus_2.terminus_2 import Terminus2

# docx goes through pandoc: the task image's markitdown has no docx support, and
# --track-changes=all keeps the redlines that two of the tasks are about.
SETUP = r"""set -e
test -z "$KEEP_DOC" || test -f "/app/documents/$KEEP_DOC"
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


# With KEEP_DOC set, leaves that one file in /app/documents and deletes the rest, plus the plain-text
# copies that Cognee's setup made, so the agent can reach the other documents only through recall.
HIDE = r"""set -e
test -n "$KEEP_DOC" || exit 0
test -f "/app/documents/$KEEP_DOC"
find /app/documents -type f ! -name "$KEEP_DOC" -delete
rm -rf /opt/cognee/docs
test ! -d /opt/cognee/data || find /opt/cognee/data -type f -delete
"""


class HideDocs:
    async def setup(self, environment):
        result = await environment.exec(HIDE, user="root")
        if result.return_code != 0:
            raise RuntimeError(f"Removing documents failed ({result.return_code}): {result.stderr}")
        await super().setup(environment)


class HideDocsClaudeCode(HideDocs, ClaudeCode):
    pass


class CogneeSetup(HideDocs):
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
