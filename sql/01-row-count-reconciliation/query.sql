-- Lesson 01: row count reconciliation.
-- Count each side on its own, then put the counts side by side.
-- Never join the raw tables before counting: duplicate keys multiply rows and hide the gap.
-- The CROSS JOIN below only pairs two one-row results.

WITH source_count AS (
    SELECT COUNT(*) AS n FROM source_policies
),
target_count AS (
    SELECT COUNT(*) AS n FROM target_policies
)
SELECT
    s.n                 AS source_rows,
    t.n                 AS target_rows,
    s.n - t.n           AS difference,
    CASE WHEN s.n = t.n THEN 'MATCH' ELSE 'MISMATCH' END AS status
FROM source_count AS s
CROSS JOIN target_count AS t;
