# 02 · Reconciling two files with pandas

## The problem

A migration finished and both policy extracts have 8 rows. The row count check from [lesson 01](../../sql/01-row-count-reconciliation/) says MATCH. Is the data right?

## The concept

Equal counts can hide three different failures:

| Failure | Example here |
| --- | --- |
| Missing in target | P007 never arrived |
| Unexpected in target | P009 appeared from nowhere |
| Changed in flight | P003 status LAPSED became ACTIVE; P004 premium 610.25 became 601.25 |

One lost row plus one extra row keeps the count at 8. To see the truth, join both files on the business key with a **full outer join**. pandas `merge(how="outer", indicator=True)` adds a `_merge` column that labels every row `left_only`, `right_only` or `both`. Rows found in both files are then compared field by field.

## Run it

```bash
pip install -r ../../requirements.txt
python reconcile.py
pytest -v
```

Output:

```
source_rows: 8
target_rows: 8
matched: 5
missing_in_target: ['P007']
unexpected_in_target: ['P009']
changed: [{'policy_id': 'P003', 'field': 'status', 'source': 'LAPSED', 'target': 'ACTIVE'}, {'policy_id': 'P004', 'field': 'premium', 'source': 610.25, 'target': 601.25}]
```

## Common mistake

Comparing columns with `!=` when either side can be blank. In pandas `NaN != NaN` is `True`, so a field that is empty in both files gets reported as a change. Treat "blank on both sides" as equal, as `reconcile.py` does.

A second one: using an inner join. It silently drops the missing and unexpected rows, which are exactly the rows you are looking for.

## Interview question

*Both tables have the same row count after a migration. How do you prove the data is identical?*

Join on the business key with a full outer join, report keys that exist on only one side, then compare every field for keys on both sides, handling nulls explicitly. For large tables, compare a hash of each row first and only inspect rows whose hashes differ.
