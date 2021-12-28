"""Collectors that read the fake signature captures kept in this project."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import List

from .config import DEFAULT_SOURCE_NAME


@dataclass
class SignatureBatch:
    wallet: str
    block_height: int
    timestamp: str
    label: str
    signatures: List[dict]
    source: str = DEFAULT_SOURCE_NAME


class BlockCollector:
    def __init__(self, data_path: str):
        self._path = Path(data_path)
        self._cache = self._load_data()

    def _load_data(self) -> List[SignatureBatch]:
        try:
            raw = json.loads(self._path.read_text())
        except OSError:
            return []

        return [SignatureBatch(**entry) for entry in raw]

    def fetch_signatures(self, wallet: str, limit: int) -> List[SignatureBatch]:
        wallet_key = wallet.lower()
        matches = [batch for batch in self._cache if wallet_key in batch.wallet.lower()]
        if not matches:
            matches = self._cache[:]
        matches.sort(key=lambda batch: batch.block_height, reverse=True)
        return matches[:limit]
