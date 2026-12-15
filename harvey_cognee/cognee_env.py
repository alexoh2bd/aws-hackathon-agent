"""Cognee settings for one trial, built from the AIsa values in .env.

The sandbox setup step (cognee_agent.py) and local test runs both use
build_cognee_env(), so the host and the sandbox run Cognee the same way.

Local use: run a command with the Cognee settings applied and a store under
.cognee_local/ (git-ignored).

    python -m harvey_cognee.cognee_env -- python harvey_cognee/cognee_ingest.py tasks/<task>/environment/documents

Never print the result of build_cognee_env(): it holds the API key.
"""

from __future__ import annotations

import argparse
import os
import shlex
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path

AISA_OPENAI_BASE_URL = "https://api.aisa.one/v1"

REQUIRED = ("AISA_API_KEY", "AISA_COGNEE_MODEL", "AISA_EMBEDDING_MODEL", "AISA_EMBEDDING_DIMENSIONS")

# Values with these prefixes in the source override the defaults below, for
# example EMBEDDING_PROVIDER=fastembed for the local-embeddings fallback.
OVERRIDE_PREFIXES = ("LLM_", "EMBEDDING_", "COGNEE_", "DB_", "VECTOR_DB_", "GRAPH_DATABASE_")


def build_cognee_env(source: Mapping[str, str], root: str, logs_dir: str) -> dict[str, str]:
    """Return the environment Cognee and cognee-mcp need.

    source: AISA_* values (and optional overrides), from .env or the agent env.
    root: absolute directory for this store's databases and files.
    logs_dir: absolute directory for Cognee's log files.
    """
    missing = [k for k in REQUIRED if not source.get(k)]
    if missing:
        raise ValueError("missing settings: " + ", ".join(missing))

    key = source["AISA_API_KEY"]
    model = source["AISA_COGNEE_MODEL"]
    env = {
        # AIsa's OpenAI-compatible endpoint. The custom provider needs the openai/ prefix.
        "LLM_PROVIDER": "custom",
        "LLM_MODEL": model if model.startswith("openai/") else f"openai/{model}",
        "LLM_ENDPOINT": AISA_OPENAI_BASE_URL,
        "LLM_API_KEY": key,
        # Set together with the LLM, or remember() fails with ProviderConfigMismatchError.
        # EMBEDDING_API_KEY does not fall back to LLM_API_KEY.
        "EMBEDDING_PROVIDER": "openai_compatible",
        "EMBEDDING_MODEL": source["AISA_EMBEDDING_MODEL"],
        "EMBEDDING_ENDPOINT": AISA_OPENAI_BASE_URL,
        "EMBEDDING_API_KEY": key,
        "EMBEDDING_DIMENSIONS": source["AISA_EMBEDDING_DIMENSIONS"],
        # One store per trial. Absolute paths only.
        "SYSTEM_ROOT_DIRECTORY": f"{root}/system",
        "DATA_ROOT_DIRECTORY": f"{root}/data",
        "COGNEE_LOGS_DIR": logs_dir,
        "TELEMETRY_DISABLED": "1",
        "ENABLE_BACKEND_ACCESS_CONTROL": "false",
        # The startup connection test can time out at 30 s.
        "COGNEE_SKIP_CONNECTION_TEST": "true",
        # cognee-mcp: without this, remember/recall default to a per-client dataset
        # ("claude_code_memory") instead of main_dataset, where ingest puts the documents.
        "COGNEE_MCP_AGENT_SCOPED": "false",
        # Advertise only remember, recall and forget (plus tool search), not the whole catalog.
        "COGNEE_MCP_TOOL_MODE": "minimal",
    }
    env.update({k: v for k, v in source.items() if k.startswith(OVERRIDE_PREFIXES) and v})
    return env


def render_env_file(env: Mapping[str, str]) -> str:
    """Render env as a file that `set -a; . file` loads in a POSIX shell."""
    return "".join(f"{k}={shlex.quote(v)}\n" for k, v in env.items())


def main() -> int:
    from dotenv import dotenv_values

    parser = argparse.ArgumentParser(description="Run a command with the Cognee settings from .env applied.")
    parser.add_argument("--env-file", type=Path, default=Path(".env"))
    parser.add_argument("--store", type=Path, default=Path(".cognee_local"), help="store directory (default .cognee_local)")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- command to run")
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("give a command after --")

    source = {k: v for k, v in dotenv_values(args.env_file).items() if v}
    store = args.store.resolve()
    env = build_cognee_env(source, store.as_posix(), (store / "logs").as_posix())
    return subprocess.call(command, env={**os.environ, **env})


if __name__ == "__main__":
    sys.exit(main())
