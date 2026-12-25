# 06 · Data-quality tests with pytest

## The problem

The payments file loaded without an error. It also contains a repeated payment ID, a payment with no claim, a payment for a claim that does not exist, a negative amount and a lowercase currency. Nothing crashed, so nobody noticed.

## The concept

A **unit test** checks that code does what you meant. A **data test** checks that the data obeys the rules the business relies on. Pipelines need both, because correct code can still load wrong data.

Most data rules fall into a handful of shapes:

| Check | Rule here | Catches |
| --- | --- | --- |
| Not null | `claim_id` is filled | PAY3 |
| Unique | `payment_id` appears once | PAY1 twice |
| Accepted values | `currency` is `GBP` | PAY4 (`gbp`) |
| Range | `amount` > 0 | PAY4 (-300) |
| References | `claim_id` exists in claims | PAY4 (CL9) |

Each check in `checks.py` returns the **rows that break the rule**, not just pass/fail. When a check fails at 3am, the person on call sees exactly which records to look at.

These are the same five tests dbt ships as built-ins (`not_null`, `unique`, `accepted_values`, `relationships`, plus range checks from packages). Writing them once by hand makes it clear what dbt is doing for you.

## Run it

```bash
python checks.py
pytest -v
```

Output:

```
payments.csv: PASS
payments_bad.csv: {'payment_id unique': 2, 'claim_id not null': 1, 'claim_id exists in claims': 1, 'amount positive': 1, 'currency is GBP': 1}
```

`pytest -v` lists one test per rule for the clean file, so a failure names the rule in the test report.

## Common mistake

Checking only row counts. Both files have 4 rows; only one is usable.

A second one: a test that says "data quality failed" without the offending rows. That turns a five-minute fix into an investigation.

## Interview question

*What is the difference between a unit test and a data test, and where does each run?*

A unit test checks transformation logic on small fixed inputs and runs in CI before code is merged. A data test checks real data against business rules and runs in the pipeline after each load, so bad data is stopped before anyone reports on it.
