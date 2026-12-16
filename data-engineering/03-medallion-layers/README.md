# 03 · Medallion layers: bronze, silver, gold

## The problem

A claims file arrives with a duplicate claim, an unreadable date, a blank amount, a negative amount and statuses typed five different ways. A report built straight on it is wrong, and nobody can tell which rows made it wrong.

## The concept

Split the pipeline into three layers, each with one job:

| Layer | Job | Here |
| --- | --- | --- |
| Bronze | Land the data exactly as received, plus where and when it came from | 6 rows, all text, `_source_file`, `_loaded_at` |
| Silver | Clean, type, deduplicate. Flag bad rows, don't delete them | 5 rows: CL1 keeps its latest version; CL3 flagged `claim_date_invalid` |
| Gold | Answer a business question from trusted rows only | Claims, paid count and value per policy |

Because bronze never changes, any silver or gold bug can be fixed and replayed from bronze. Because silver flags instead of deleting, you can count exactly what was excluded and why.

## Run it

```bash
python medallion.py
pytest -v
```

Output:

```
bronze: 6 rows
silver: 5 rows

policy_id  claims  paid  total_amount
       P1       1     1        1200.0
       P2       1     1         300.0
```

## Common mistake

Cleaning in bronze. If bronze trims spaces or drops bad rows, the original file is gone, and when the cleaning rule turns out wrong there is nothing to rebuild from.

A second one: deleting bad rows in silver. CL3 and CL4 would vanish without a trace. Flag them and let the gold rule (or a quality gate) decide what to exclude.

## Interview question

*Why keep a bronze layer at all if silver has the clean data?*

Bronze is the replayable source of truth. It lets you rebuild silver and gold after a logic fix, audit what was received against what was reported, and debug a number by tracing it back to the exact file and load time.
