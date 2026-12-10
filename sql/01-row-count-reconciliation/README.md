# 01 · Row count reconciliation

## The problem

A migration moves 10 policies from a source system to a target. Before anyone trusts the target, the first question is simple: **did every row arrive?**

## The concept

Row count reconciliation compares how many records left the source with how many landed in the target. It is the first check in any data migration or pipeline run, because it is cheap and catches the biggest failures: a filter that dropped rows, a load that stopped halfway, a file that never arrived.

The method:

1. Count the source on its own.
2. Count the target on its own.
3. Put the two numbers side by side and report the difference and a status.

Counting each side separately matters. If you join the tables first, duplicate keys can multiply rows and make the counts look right when they are not.

## Run it

```bash
sqlite3 :memory: ".read data.sql" ".read query.sql"
pytest test_query.py -v
```

Result:

| source_rows | target_rows | difference | status |
| --- | --- | --- | --- |
| 10 | 8 | 2 | MISMATCH |

## Common mistake

Treating a matching count as proof the data is right. Counts can match while values differ, or while one row is missing and a duplicate takes its place. A count check says **how many**, not **which ones**. Finding which rows are missing is lesson 04 (anti-joins).

## Interview question

*"Your source and target row counts match. Is the migration correct?"*

Not necessarily. Matching counts rule out lost or extra rows in total, but not duplicates replacing missing rows, or changed values. The next checks are key-level comparison (which rows exist on each side) and value-level comparison (sums, hashes) on the columns that matter.
