-- The same question written with NOT IN. It looks right, and it returns nothing.
-- One NULL in the subquery makes every NOT IN comparison UNKNOWN, never TRUE.

SELECT c.claim_id, c.policy_id, c.amount
FROM claims AS c
WHERE c.policy_id NOT IN (SELECT policy_id FROM policies)
ORDER BY c.claim_id;
