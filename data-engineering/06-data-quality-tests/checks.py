"""Lesson 06: reusable data-quality checks.

Each check returns the rows that break the rule. An empty result means pass.
Returning the rows, not just True/False, is what makes a failure easy to fix.
"""

import pandas as pd

VALID_CLAIMS = {"CL1", "CL2", "CL3", "CL4", "CL5"}


def not_null(df: pd.DataFrame, col: str) -> pd.DataFrame:
    return df[df[col].isna()]


def unique(df: pd.DataFrame, col: str) -> pd.DataFrame:
    return df[df[col].duplicated(keep=False)]


def accepted_values(df: pd.DataFrame, col: str, allowed: set) -> pd.DataFrame:
    return df[~df[col].isin(allowed) & df[col].notna()]


def positive(df: pd.DataFrame, col: str) -> pd.DataFrame:
    return df[df[col] <= 0]


def references(df: pd.DataFrame, col: str, valid_keys: set) -> pd.DataFrame:
    """Foreign key check: every value must exist in the parent table."""
    return df[df[col].notna() & ~df[col].isin(valid_keys)]


def run_all(df: pd.DataFrame) -> dict:
    """Every rule for the payments table, with the rows that break it."""
    return {
        "payment_id not null": not_null(df, "payment_id"),
        "payment_id unique": unique(df, "payment_id"),
        "claim_id not null": not_null(df, "claim_id"),
        "claim_id exists in claims": references(df, "claim_id", VALID_CLAIMS),
        "amount positive": positive(df, "amount"),
        "currency is GBP": accepted_values(df, "currency", {"GBP"}),
    }


if __name__ == "__main__":
    from pathlib import Path

    for name in ["payments.csv", "payments_bad.csv"]:
        df = pd.read_csv(Path(__file__).parent / name)
        failures = {rule: len(rows) for rule, rows in run_all(df).items() if len(rows)}
        print(f"{name}: {'PASS' if not failures else failures}")
