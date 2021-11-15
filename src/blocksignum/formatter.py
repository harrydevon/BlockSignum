"""Helpers that turn signature batches into readable fragments."""
from __future__ import annotations

import json
from typing import Iterable

from .collector import SignatureBatch


def bucket_summary(signature: dict) -> str:
    note = signature.get("note") or "untitled chunk"
    return f"- {signature.get('id', 'unk')} · {note}"


def _preview_lines(signatures: Iterable[dict]) -> Iterable[str]:
    for signature in signatures:
        yield bucket_summary(signature)


def format_section_digest(section: SignatureBatch, detail: bool = False) -> str:
    info_line = f"{section.block_height} · {section.label} ({len(section.signatures)} sigs)"
    context_line = f"{section.timestamp} · wallet {section.wallet} · {section.source}"
    preview = "\n".join(_preview_lines(section.signatures[:2]))

    payload = [info_line, context_line]
    if preview:
        payload.append(f"Samples:\n{preview}")

    if detail:
        detail_blob = json.dumps(section.signatures, indent=2)
        payload.append(detail_blob)

    return "\n".join(payload)
