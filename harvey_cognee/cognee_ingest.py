"""Ingest one task's documents into Cognee before the agent starts.

Runs inside the trial sandbox, from the setup step in cognee_agent.py, and on the
host for testing. Cognee reads its settings from the environment, so source the
Cognee .env file first:

    set -a; . /opt/cognee/.env; set +a
    /opt/cognee/venv/bin/python /opt/cognee/cognee_ingest.py /app/documents

Each document becomes one Cognee data item. Its text starts with
"Source: <filename>", and the filename is also its label, its metadata and its
node set, so every chunk the graph extracts stays linked to the file it came from.

--convert-only converts the documents and prints the counts without calling Cognee
or any model.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
import time
from email import policy
from email.parser import BytesParser
from pathlib import Path

DEFAULT_DATASET = "main_dataset"

# Cognee fails late and unclearly when one of these is missing. In particular,
# setting the LLM without the embedding provider makes remember() fail with
# ProviderConfigMismatchError.
REQUIRED_ENV = (
    "LLM_PROVIDER",
    "LLM_MODEL",
    "LLM_API_KEY",
    "EMBEDDING_PROVIDER",
    "EMBEDDING_MODEL",
    "EMBEDDING_DIMENSIONS",
    "SYSTEM_ROOT_DIRECTORY",
    "DATA_ROOT_DIRECTORY",
)


def eml_to_text(path: Path, markitdown) -> str:
    """Render an email as headers, body and attachment names."""
    msg = BytesParser(policy=policy.default).parse(path.open("rb"))
    lines = [f"{h}: {msg[h]}" for h in ("From", "To", "Cc", "Date", "Subject") if msg[h]]

    body = msg.get_body(preferencelist=("plain", "html"))
    text = ""
    if body is not None:
        text = body.get_content()
        if body.get_content_type() == "text/html":
            # markitdown turns HTML into readable markdown
            from io import BytesIO

            text = markitdown.convert_stream(BytesIO(text.encode()), file_extension=".html").text_content

    attachments = [part.get_filename() for part in msg.iter_attachments() if part.get_filename()]
    if attachments:
        lines.append("Attachments: " + ", ".join(attachments))
    return "\n".join(lines) + "\n\n" + text.strip()


def convert(path: Path, markitdown) -> str:
    if path.suffix.lower() == ".eml":
        return eml_to_text(path, markitdown)
    try:
        return markitdown.convert(str(path)).text_content
    except Exception as exc:  # unknown format: fall back to the raw text
        print(f"warning: markitdown failed on {path.name} ({exc}); reading it as text", file=sys.stderr)
        return path.read_text(errors="replace")


def load_documents(docs_dir: Path) -> list[tuple[str, str]]:
    from markitdown import MarkItDown

    md = MarkItDown()
    files = sorted(p for p in docs_dir.iterdir() if p.is_file() and not p.name.startswith("."))
    if not files:
        raise SystemExit(f"no documents found in {docs_dir}")
    return [(p.name, convert(p, md)) for p in files]


async def ingest(docs: list[tuple[str, str]], dataset: str, improve: bool) -> dict:
    import cognee
    from cognee.tasks.ingestion.data_item import DataItem

    items = [
        DataItem(
            data=f"Source: {name}\n\n{text}",
            label=name,
            external_metadata={"source": name},
            node_set=[name],
            literal_text=True,
        )
        for name, text in docs
    ]

    started = time.monotonic()
    await cognee.remember(items, dataset_name=dataset, self_improvement=improve)
    remember_sec = time.monotonic() - started

    # Warm-up: the first query after ingest initializes the retrievers. CHUNKS
    # needs no LLM call, so this also checks the vector store on its own.
    from cognee import SearchType

    started = time.monotonic()
    hits = await cognee.recall("list of documents in this matter", query_type=SearchType.CHUNKS,
                               datasets=[dataset], top_k=3)
    return {
        "remember_sec": round(remember_sec, 1),
        "warmup_recall_sec": round(time.monotonic() - started, 1),
        "warmup_hits": len(hits),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("docs_dir", type=Path)
    parser.add_argument("--dataset", default=DEFAULT_DATASET)
    parser.add_argument("--improve", action="store_true", help="run Cognee's improve step after cognify (slower)")
    parser.add_argument("--manifest", type=Path, help="also write the summary JSON to this path")
    parser.add_argument("--convert-only", action="store_true", help="convert and count, without Cognee")
    args = parser.parse_args()

    started = time.monotonic()
    docs = load_documents(args.docs_dir)
    summary: dict = {
        "dataset": args.dataset,
        "documents": [{"name": n, "chars": len(t)} for n, t in docs],
        "total_chars": sum(len(t) for _, t in docs),
        "convert_sec": round(time.monotonic() - started, 1),
    }

    if not args.convert_only:
        missing = [k for k in REQUIRED_ENV if not os.environ.get(k)]
        if missing:
            raise SystemExit("missing Cognee settings: " + ", ".join(missing) + " (source the Cognee .env first)")
        summary["llm_model"] = os.environ["LLM_MODEL"]
        summary["embedding_model"] = os.environ["EMBEDDING_MODEL"]
        summary.update(asyncio.run(ingest(docs, args.dataset, args.improve)))

    summary["total_sec"] = round(time.monotonic() - started, 1)
    out = json.dumps(summary, indent=2)
    print(out)
    if args.manifest:
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
