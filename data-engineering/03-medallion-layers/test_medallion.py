"""Lesson 03 check: each layer has one job, and the row counts prove it."""

from pathlib import Path

from medallion import bronze, gold, silver

RAW = Path(__file__).parent / "raw_claims.csv"


def layers():
    b = bronze(RAW, "2026-12-16T08:00:00")
    s = silver(b)
    return b, s, gold(s)


def test_bronze_keeps_every_row_unchanged():
    b, _, _ = layers()
    assert len(b) == 6
    assert b.loc[1, "status"] == " Paid "  # untouched, spaces and all
    assert set(b["_source_file"]) == {"raw_claims.csv"}


def test_silver_keeps_latest_version_and_cleans_it():
    _, s, _ = layers()
    assert list(s["claim_id"]) == ["CL1", "CL2", "CL3", "CL4", "CL5"]
    assert s.set_index("claim_id").loc["CL1", "status"] == "Paid"


def test_silver_flags_bad_rows_instead_of_dropping_them():
    _, s, _ = layers()
    rows = s.set_index("claim_id")
    assert rows.loc["CL3", "claim_date_invalid"]
    assert rows.loc["CL2", "claim_amount"] != rows.loc["CL2", "claim_amount"]  # NaN


def test_gold_uses_trusted_rows_only():
    _, _, g = layers()
    by_policy = g.set_index("policy_id")
    assert set(by_policy.index) == {"P1", "P2"}  # P3's only claim is negative
    assert by_policy.loc["P1", "total_amount"] == 1200.0  # CL3 has a bad date
    assert by_policy.loc["P2", "paid"] == 1
