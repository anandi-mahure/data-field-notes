"""Lesson 04 check: NOT EXISTS finds the orphan claim; NOT IN silently misses it."""

import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def run(sql_file, extra_sql=""):
    con = sqlite3.connect(":memory:")
    con.executescript((HERE / "data.sql").read_text())
    if extra_sql:
        con.execute(extra_sql)
    return con.execute((HERE / sql_file).read_text()).fetchall()


def test_not_exists_finds_the_orphan():
    assert run("query.sql") == [("CL3", "P999", 450.0)]


def test_not_in_returns_nothing_when_a_null_is_present():
    assert run("not_in_trap.sql") == []


def test_not_in_works_once_the_null_is_gone():
    rows = run("not_in_trap.sql", "DELETE FROM policies WHERE policy_id IS NULL")
    assert rows == [("CL3", "P999", 450.0)]


def test_no_orphans_when_every_policy_exists():
    rows = run("query.sql", "INSERT INTO policies VALUES ('P999', 'Pet')")
    assert rows == []
