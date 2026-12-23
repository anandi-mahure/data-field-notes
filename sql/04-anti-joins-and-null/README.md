# 04 · Anti-joins and the NOT IN trap

## The problem

Every claim should belong to a policy that exists. Claim CL3 points at policy P999, which was never loaded. Finance wants a list of these orphan claims before month end.

## The concept

"Rows in A with no match in B" is an **anti-join**. SQL has three common ways to write it:

| Pattern | Safe with NULLs? |
| --- | --- |
| `WHERE NOT EXISTS (SELECT 1 FROM b WHERE b.key = a.key)` | Yes |
| `LEFT JOIN b ON b.key = a.key WHERE b.key IS NULL` | Yes |
| `WHERE a.key NOT IN (SELECT key FROM b)` | **No** |

`NOT IN` breaks because SQL uses three-valued logic. `'P999' NOT IN ('P001', 'P002', 'P003', NULL)` expands to `'P999' <> 'P001' AND ... AND 'P999' <> NULL`. The last comparison is UNKNOWN, so the whole condition is UNKNOWN, and the row is dropped. One NULL in the subquery hides every orphan, with no error.

In Spark the same operation is a `left_anti` join.

## Run it

```bash
sqlite3 :memory: ".read data.sql" ".read query.sql"
sqlite3 :memory: ".read data.sql" ".read not_in_trap.sql"
pytest -v
```

`query.sql` returns `CL3|P999|450.0`. `not_in_trap.sql` returns nothing.

## Common mistake

Trusting an empty result. "No orphans found" from a `NOT IN` query can mean the data is clean, or that one NULL key slipped in. Use `NOT EXISTS`, and run a separate check for NULL keys, because a NULL key is a defect of its own.

## Interview question

*Why might `NOT IN` return no rows when `NOT EXISTS` returns some?*

If the subquery returns a NULL, every `NOT IN` comparison evaluates to UNKNOWN rather than TRUE, so no row qualifies. `NOT EXISTS` only checks whether a matching row exists, so NULLs in the subquery don't affect it.
