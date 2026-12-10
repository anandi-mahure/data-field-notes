"""Lesson 01 check: the query must report 10 source rows, 8 target rows, a gap of 2."""

import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def run_lesson():
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "data.sql").read_text())
    return con.execute((HERE / "query.sql").read_text()).fetchone()


def test_counts_and_difference():
    source_rows, target_rows, difference, status = run_lesson()
    assert (source_rows, target_rows, difference) == (10, 8, 2)
    assert status == "MISMATCH"


def test_match_when_target_is_complete():
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "data.sql").read_text())
    con.execute("INSERT INTO target_policies SELECT * FROM source_policies "
                "WHERE policy_id IN ('P009', 'P010')")
    row = con.execute((HERE / "query.sql").read_text()).fetchone()
    assert row == (10, 10, 0, "MATCH")
