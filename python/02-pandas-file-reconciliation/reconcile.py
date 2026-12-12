"""Lesson 02: reconcile two policy extracts row by row and field by field."""

from pathlib import Path

import pandas as pd

KEY = "policy_id"
COMPARE = ["customer_id", "premium", "status"]


def reconcile(source: pd.DataFrame, target: pd.DataFrame) -> dict:
    """Split rows into missing, unexpected and changed, keyed on policy_id."""
    merged = source.merge(
        target, on=KEY, how="outer", suffixes=("_src", "_tgt"), indicator=True
    )

    missing = merged.loc[merged["_merge"] == "left_only", KEY].tolist()
    unexpected = merged.loc[merged["_merge"] == "right_only", KEY].tolist()

    both = merged[merged["_merge"] == "both"]
    changes = []
    for col in COMPARE:
        src, tgt = both[f"{col}_src"], both[f"{col}_tgt"]
        # NaN != NaN is True, so a blank on both sides is not a change
        diff = both[(src != tgt) & ~(src.isna() & tgt.isna())]
        for _, row in diff.iterrows():
            changes.append(
                {KEY: row[KEY], "field": col,
                 "source": row[f"{col}_src"], "target": row[f"{col}_tgt"]}
            )

    return {
        "source_rows": len(source),
        "target_rows": len(target),
        "matched": len(both) - len({c[KEY] for c in changes}),
        "missing_in_target": missing,
        "unexpected_in_target": unexpected,
        "changed": sorted(changes, key=lambda c: (c[KEY], c["field"])),
    }


if __name__ == "__main__":
    here = Path(__file__).parent
    result = reconcile(
        pd.read_csv(here / "source_policies.csv"),
        pd.read_csv(here / "target_policies.csv"),
    )
    for name, value in result.items():
        print(f"{name}: {value}")
