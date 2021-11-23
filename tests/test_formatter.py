from blocksignum.collector import SignatureBatch
from blocksignum.formatter import format_section_digest


def sample_batch() -> SignatureBatch:
    return SignatureBatch(
        wallet="0xCafe129",
        block_height=13300000,
        timestamp="2021-11-01T09:15:12Z",
        label="Tester",
        signatures=[
            {"id": "sig-999", "note": "Test sample"},
            {"id": "sig-1000", "note": "Another note"},
        ],
    )


def test_format_compact_digest():
    digest = format_section_digest(sample_batch())
    assert "block_height" not in digest
    assert "Samples" in digest


def test_format_with_detail():
    digest = format_section_digest(sample_batch(), detail=True)
    assert "sig-999" in digest
    assert "Test sample" in digest
