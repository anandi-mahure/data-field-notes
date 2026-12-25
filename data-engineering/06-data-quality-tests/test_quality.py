"""Lesson 06 check: data tests pass on good data and name every broken rule on bad data."""

from pathlib import Path

import pandas as pd
import pytest

from checks import run_all

HERE = Path(__file__).parent
RULES = list(run_all(pd.read_csv(HERE / "payments.csv")))


@pytest.mark.parametrize("rule", RULES)
def test_clean_file_passes_every_rule(rule):
    result = run_all(pd.read_csv(HERE / "payments.csv"))[rule]
    assert result.empty, f"{rule} failed on:\n{result}"


def test_bad_file_breaks_exactly_these_rules():
    result = run_all(pd.read_csv(HERE / "payments_bad.csv"))
    broken = {rule: list(rows["payment_id"]) for rule, rows in result.items() if len(rows)}
    assert broken == {
        "payment_id unique": ["PAY1", "PAY1"],
        "claim_id not null": ["PAY3"],
        "claim_id exists in claims": ["PAY4"],
        "amount positive": ["PAY4"],
        "currency is GBP": ["PAY4"],
    }
