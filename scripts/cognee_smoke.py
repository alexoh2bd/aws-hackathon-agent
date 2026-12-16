"""Cognee success check on the host: load sources, quit, then ask in a fresh process.

Run from the repo root, so Cognee picks up the AIsa settings in .env:

    .venv\\Scripts\\python scripts\\cognee_smoke.py load <file> [<file> ...]
    .venv\\Scripts\\python scripts\\cognee_smoke.py ask "<question>"

Each file is stored with cognee.remember, prefixed with "Source: <filename>".
.eml files are decoded to their headers and plain-text body first.
"""

import asyncio
import email
import email.policy
import logging
import os
import pathlib
import sys

os.environ.setdefault("LOG_LEVEL", "WARNING")

import cognee  # noqa: E402  (loads .env on import)
import litellm  # noqa: E402

# Cognee asks litellm about model names it does not know (AIsa's), and litellm
# prints a "Provider List" banner each time before Cognee handles the error.
litellm.suppress_debug_info = True
# Cognee looks for a Hugging Face repo named after the AIsa embedding model, does
# not find one, and logs a long traceback before falling back to TikToken token
# counts. The fallback is fine; the openai_compatible engine ignores
# HUGGINGFACE_TOKENIZER, so muting this logger is the only way to quiet it.
logging.getLogger("tokenizer_resolver").setLevel(logging.ERROR)

DATASET = "smoke"


def read_text(path: pathlib.Path) -> str:
    if path.suffix.lower() == ".eml":
        msg = email.message_from_bytes(path.read_bytes(), policy=email.policy.default)
        headers = "\n".join(f"{h}: {msg[h]}" for h in ("From", "To", "Cc", "Subject") if msg[h])
        body = msg.get_body(preferencelist=("plain",))
        return f"{headers}\n\n{body.get_content() if body else ''}"
    return path.read_text(encoding="utf-8")


async def load(paths: list[str]) -> None:
    for path in map(pathlib.Path, paths):
        await cognee.remember(f"Source: {path.name}\n\n{read_text(path)}", dataset_name=DATASET)
        print(f"Loaded {path.name}")
    print("Done. Memory is on disk; you can quit now.")


async def ask(question: str) -> None:
    for result in await cognee.recall(question, datasets=[DATASET]):
        print(getattr(result, "text", None) or result)


async def main() -> None:
    command, *args = sys.argv[1:] or ["help"]
    if command == "load" and args:
        await load(args)
    elif command == "ask" and args:
        await ask(" ".join(args))
    else:
        sys.exit(__doc__)
    await cognee.wait_for_background_tasks()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    asyncio.run(main())
