"""Simple helper to dump a digest into the sprint notes."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

from blocksignum.collector import BlockCollector
from blocksignum.config import DEFAULT_DATA_PATH
from blocksignum.formatter import format_section_digest


def main() -> None:
    collector = BlockCollector(data_path=DEFAULT_DATA_PATH)
    entries = collector.fetch_signatures(wallet="0xCafe129", limit=3)
    notes_path = Path("docs/notes.md")
    timestamp = datetime.utcnow().isoformat()

    payload = [f"## Auto digest {timestamp}"]
    for entry in entries:
        payload.append(format_section_digest(entry))

    notes_path.write_text(notes_path.read_text().rstrip() + "\n\n" + "\n\n".join(payload) + "\n")
    print("Rerendered notes at", timestamp)


if __name__ == "__main__":
    main()
