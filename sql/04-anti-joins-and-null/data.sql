-- Lesson 04 sample data: claims that should each belong to a live policy.
-- CL3 points at P999, which does not exist: an orphan claim.
-- One policy row was migrated with a blank (NULL) policy_id: a common load defect.

DROP TABLE IF EXISTS policies;
DROP TABLE IF EXISTS claims;

CREATE TABLE policies (
    policy_id TEXT,
    product   TEXT
);

CREATE TABLE claims (
    claim_id  TEXT PRIMARY KEY,
    policy_id TEXT,
    amount    REAL
);

INSERT INTO policies VALUES
    ('P001', 'Motor'),
    ('P002', 'Home'),
    ('P003', 'Travel'),
    (NULL,   'Motor');

INSERT INTO claims VALUES
    ('CL1', 'P001', 1200.00),
    ('CL2', 'P002',  300.00),
    ('CL3', 'P999',  450.00),
    ('CL4', 'P003',   80.00);
