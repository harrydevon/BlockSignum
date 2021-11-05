"""Command line driver for BlockSignum."""
from __future__ import annotations

import argparse

from .collector import BlockCollector
from .config import DEFAULT_LIMIT, DEFAULT_WALLET
from .formatter import format_section_digest


def main_cli() -> None:
    parser = argparse.ArgumentParser(
        description="Collect a breakdown of handcrafted block signatures for a wallet."
    )
    parser.add_argument(
        "--wallet",
        default=DEFAULT_WALLET,
        help="Wallet label to focus the digest on.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=DEFAULT_LIMIT,
        help="How many block entries to inspect.",
    )
    parser.add_argument(
        "--detail",
        action="store_true",
        help="Print the raw signature batch as JSON for inspection.",
    )

    args = parser.parse_args()
    collector = BlockCollector(data_path="data/fake_blocks.json")
    bundle = collector.fetch_signatures(wallet=args.wallet, limit=args.limit)

    digest = []
    for entry in bundle:
        digest.append(format_section_digest(entry, detail=args.detail))

    print("BlockSignum Digest:")
    print("\n".join(digest))


if __name__ == "__main__":
    main_cli()
