"""Lesson 03: one raw file through bronze, silver and gold."""

from pathlib import Path

import pandas as pd


def bronze(path: Path, loaded_at: str) -> pd.DataFrame:
    """Land the file exactly as received, as text, plus where and when."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    df["_source_file"] = path.name
    df["_loaded_at"] = loaded_at
    return df


def silver(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and type every row, keep the latest version of each claim."""
    out = df.drop(columns=["_source_file", "_loaded_at"])
    out["status"] = out["status"].str.strip().str.title().replace("", None)
    out["claim_date"] = pd.to_datetime(out["claim_date"], format="%Y-%m-%d", errors="coerce")
    out["claim_date_invalid"] = out["claim_date"].isna() & (df["claim_date"] != "")
    out["claim_amount"] = pd.to_numeric(out["claim_amount"].replace("", None))
    out["updated_at"] = pd.to_datetime(out["updated_at"])
    latest = out.sort_values("updated_at").groupby("claim_id").tail(1)
    return latest.sort_values("claim_id").reset_index(drop=True)


def gold(df: pd.DataFrame) -> pd.DataFrame:
    """Answer one business question: paid claims and value per policy.

    Only trusted rows feed gold: valid date, amount present and positive.
    """
    trusted = df[~df["claim_date_invalid"] & (df["claim_amount"] > 0)]
    return (
        trusted.groupby("policy_id")
        .agg(claims=("claim_id", "count"),
             paid=("status", lambda s: (s == "Paid").sum()),
             total_amount=("claim_amount", "sum"))
        .reset_index()
    )


if __name__ == "__main__":
    raw = bronze(Path(__file__).parent / "raw_claims.csv", "2026-12-16T08:00:00")
    clean = silver(raw)
    print(f"bronze: {len(raw)} rows\nsilver: {len(clean)} rows\n")
    print(gold(clean).to_string(index=False))
