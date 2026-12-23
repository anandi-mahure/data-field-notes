-- Lesson 04: find claims whose policy does not exist (orphans).
-- NOT EXISTS is safe even when policies.policy_id contains NULL.

SELECT c.claim_id, c.policy_id, c.amount
FROM claims AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM policies AS p
    WHERE p.policy_id = c.policy_id
)
ORDER BY c.claim_id;
