# 05 · Target leakage: the model that cheats

## The problem

A fraud model scores 0.988 ROC AUC on held-out claims. It looks ready to ship. In production it would collapse, because one of its inputs does not exist yet when a claim is filed.

## The concept

**Target leakage** is when a feature carries information that is only available after the outcome is known. The model learns the answer instead of the pattern.

Here, `investigator_assigned` is set by the fraud team after reviewing a claim, so it is almost a copy of the label. The model scores claims on the day they are filed, when that column is always empty.

The fix is to record, for every column, **when it becomes known**, and keep only columns that exist at prediction time:

| Column | Known at | Usable? |
| --- | --- | --- |
| `claim_amount` | filing | Yes |
| `days_since_policy_start` | filing | Yes |
| `prior_claims` | filing | Yes |
| `investigator_assigned` | after review | **No** |

## Run it

```bash
pip install -r ../../requirements.txt
python leakage.py
pytest -v
```

Output:

```
claims: 2000, fraud rate: 10.9%
AUC with every column:     0.988
AUC with filed-time only:  0.664
```

0.664 is the honest number. It is lower, and it is the one the business can rely on.

## Common mistake

Treating a very high score as good news. A near-perfect result on a hard problem like fraud should trigger a check, not a celebration: look at which features carry the weight and ask when each one is populated.

A second one: a random train/test split hides leakage that comes from time. Status codes, closure dates and payment amounts are all filled in later. Split by date, so the model is tested only on claims that came after the ones it learned from.

## Interview question

*Your model scores 0.99 AUC in validation and fails in production. What do you check first?*

Leakage. For each top feature, ask whether it is available at the moment the prediction is made. Then check the split: if rows from the same period or the same customer sit in both train and test, the validation score is optimistic.
