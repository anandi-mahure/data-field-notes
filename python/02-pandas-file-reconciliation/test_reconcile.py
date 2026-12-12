"""Lesson 02 check: equal row counts can still hide missing, extra and changed rows."""

from pathlib import Path

import pandas as pd

from reconcile import reconcile

HERE = Path(__file__).parent


def load():
    return (pd.read_csv(HERE / "source_policies.csv"),
            pd.read_csv(HERE / "target_policies.csv"))


def test_row_counts_match_but_data_does_not():
    result = reconcile(*load())
    assert result["source_rows"] == result["target_rows"] == 8
    assert result["missing_in_target"] == ["P007"]
    assert result["unexpected_in_target"] == ["P009"]


def test_field_level_changes_are_reported():
    changed = reconcile(*load())["changed"]
    assert [(c["policy_id"], c["field"]) for c in changed] == [
        ("P003", "status"),
        ("P004", "premium"),
    ]
    assert reconcile(*load())["matched"] == 5


def test_identical_files_reconcile_cleanly():
    source, _ = load()
    result = reconcile(source, source.copy())
    assert result["matched"] == 8
    assert not (result["missing_in_target"] or result["unexpected_in_target"]
                or result["changed"])


def test_blank_on_both_sides_is_not_a_change():
    source, _ = load()
    source.loc[0, "status"] = None
    target = source.copy()
    assert reconcile(source, target)["changed"] == []
