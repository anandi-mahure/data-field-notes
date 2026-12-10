-- Lesson 01 sample data: a policy table copied from a source system to a target.
-- 10 policies leave the source; only 8 arrive in the target (P009 and P010 are lost).

DROP TABLE IF EXISTS source_policies;
DROP TABLE IF EXISTS target_policies;

CREATE TABLE source_policies (
    policy_id      TEXT PRIMARY KEY,
    product        TEXT,
    annual_premium REAL
);

CREATE TABLE target_policies (
    policy_id      TEXT PRIMARY KEY,
    product        TEXT,
    annual_premium REAL
);

INSERT INTO source_policies VALUES
    ('P001', 'Motor',  420.00),
    ('P002', 'Home',   310.50),
    ('P003', 'Travel',  85.00),
    ('P004', 'Motor',  515.25),
    ('P005', 'Home',   290.00),
    ('P006', 'Life',   960.00),
    ('P007', 'Motor',  388.75),
    ('P008', 'Travel',  92.40),
    ('P009', 'Home',   330.00),
    ('P010', 'Life',  1120.00);

INSERT INTO target_policies VALUES
    ('P001', 'Motor',  420.00),
    ('P002', 'Home',   310.50),
    ('P003', 'Travel',  85.00),
    ('P004', 'Motor',  515.25),
    ('P005', 'Home',   290.00),
    ('P006', 'Life',   960.00),
    ('P007', 'Motor',  388.75),
    ('P008', 'Travel',  92.40);
