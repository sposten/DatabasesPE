-- ShelfKeeper: 02_seed.sql — Realistic Sample Dataset
-- Uses placeholder example.com emails and synthetic dates anchored around 2026-12-01.

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

INSERT INTO categories (category_id, name, loan_days, daily_fine_cents) VALUES
    (1, 'Books',             14,  25),
    (2, 'Power Tools',        3, 200),
    (3, 'Hand Tools',         7, 100),
    (4, 'Kitchen & Camping',  7, 150);

INSERT INTO members (member_id, full_name, email, phone, joined_at, status) VALUES
    (1, 'Maya Chen',      'maya.chen@example.com',      '555-0101', '2026-01-14T15:00:00Z', 'active'),
    (2, 'Devon Brooks',   'devon.brooks@example.com',   '555-0102', '2026-02-03T18:20:00Z', 'active'),
    (3, 'Priya Nair',     'priya.nair@example.com',     '555-0103', '2026-03-19T12:10:00Z', 'active'),
    (4, 'Lucas Morales',  'lucas.morales@example.com',  '555-0104', '2026-04-08T09:45:00Z', 'active'),
    (5, 'Hannah Kim',     'hannah.kim@example.com',     '555-0105', '2026-05-22T16:30:00Z', 'active'),
    (6, 'Omar Farooq',    'omar.farooq@example.com',    '555-0106', '2026-06-11T11:05:00Z', 'suspended'),
    (7, 'Chloe Bennett',  'chloe.bennett@example.com',  NULL,       '2026-07-29T14:50:00Z', 'active'),
    (8, 'Sam Rivera',     'sam.rivera@example.com',     '555-0108', '2026-09-02T17:15:00Z', 'active');

INSERT INTO items (item_id, sku, title, category_id, replacement_cost_cents, condition, acquired_date) VALUES
    (1,  'BK-001', 'Designing Data-Intensive Applications', 1,  4500, 'good',      '2026-01-10'),
    (2,  'BK-002', 'The Pragmatic Programmer',              1,  4200, 'excellent', '2026-01-10'),
    (3,  'BK-003', 'SQL Performance Explained',             1,  3500, 'good',      '2026-02-15'),
    (4,  'BK-004', 'Salt Fat Acid Heat',                    1,  3200, 'fair',      '2026-03-01'),
    (5,  'PT-001', 'Cordless 18V Hammer Drill',             2, 14900, 'good',      '2026-01-20'),
    (6,  'PT-002', 'Random Orbit Sander 5-Inch',            2,  8900, 'good',      '2026-02-10'),
    (7,  'PT-003', 'Compact Circular Saw 6.5-Inch',         2, 12900, 'repair',    '2026-02-25'),
    (8,  'HT-001', 'Torque Wrench 3/8-Inch Drive',          3,  6500, 'excellent', '2026-03-12'),
    (9,  'HT-002', 'Japanese Pull Saw (Ryoba)',             3,  3800, 'good',      '2026-04-04'),
    (10, 'HT-003', 'Stud Finder & Laser Level Kit',         3,  5400, 'good',      '2026-05-01'),
    (11, 'KC-001', 'Cast Iron Dutch Oven 6-Quart',          4,  7800, 'excellent', '2026-04-18'),
    (12, 'KC-002', '2-Person Backpacking Tent',             4, 18500, 'good',      '2026-05-15');

-- Historical (returned) loans + currently open loans as of 2026-12-01
INSERT INTO loans (loan_id, item_id, member_id, checked_out_at, due_at, returned_at) VALUES
    (1,  1, 1, '2026-10-01T10:00:00Z', '2026-10-15T10:00:00Z', '2026-10-12T14:30:00Z'),
    (2,  5, 2, '2026-10-05T11:00:00Z', '2026-10-08T11:00:00Z', '2026-10-10T16:00:00Z'), -- 2 days late ($4.00)
    (3,  8, 3, '2026-10-10T09:00:00Z', '2026-10-17T09:00:00Z', '2026-10-16T17:45:00Z'),
    (4,  1, 4, '2026-10-18T13:00:00Z', '2026-11-01T13:00:00Z', '2026-10-30T11:00:00Z'),
    (5,  5, 1, '2026-10-20T15:00:00Z', '2026-10-23T15:00:00Z', '2026-10-23T10:15:00Z'),
    (6,  6, 6, '2026-10-25T10:00:00Z', '2026-10-28T10:00:00Z', '2026-11-02T12:00:00Z'), -- 5 days late ($10.00)
    (7, 11, 5, '2026-11-01T14:00:00Z', '2026-11-08T14:00:00Z', '2026-11-07T18:00:00Z'),
    (8,  2, 3, '2026-11-03T12:00:00Z', '2026-11-17T12:00:00Z', '2026-11-15T09:30:00Z'),
    (9,  5, 4, '2026-11-10T16:00:00Z', '2026-11-13T16:00:00Z', '2026-11-13T14:00:00Z'),
    (10, 9, 2, '2026-11-12T10:00:00Z', '2026-11-19T10:00:00Z', '2026-11-18T16:20:00Z'),
    -- Currently checked out (returned_at IS NULL) as of 2026-12-01T12:00:00Z
    (11, 1, 5, '2026-11-10T10:00:00Z', '2026-11-24T10:00:00Z', NULL), -- OVERDUE (7 days)
    (12, 5, 3, '2026-11-25T14:00:00Z', '2026-11-28T14:00:00Z', NULL), -- OVERDUE (2 full days as of 2026-12-01T12:00:00Z)
    (13, 10, 1, '2026-11-28T11:00:00Z', '2026-12-05T11:00:00Z', NULL), -- On time
    (14, 12, 7, '2026-11-29T15:00:00Z', '2026-12-06T15:00:00Z', NULL); -- On time

INSERT INTO reservations (reservation_id, item_id, member_id, created_at, expires_at, status) VALUES
    (1, 5, 8, '2026-11-27T09:00:00Z', '2026-12-04T09:00:00Z', 'waiting'),
    (2, 1, 2, '2026-11-28T16:00:00Z', '2026-12-05T16:00:00Z', 'waiting'),
    (3, 8, 4, '2026-10-12T10:00:00Z', '2026-10-19T10:00:00Z', 'fulfilled');

INSERT INTO fines (fine_id, loan_id, member_id, amount_cents, reason, assessed_at, paid_at) VALUES
    (1, 2, 2,  400, 'Returned Cordless 18V Hammer Drill 2 days late', '2026-10-10T16:05:00Z', '2026-10-12T11:00:00Z'),
    (2, 6, 6, 1000, 'Returned Random Orbit Sander 5 days late',       '2026-11-02T12:10:00Z', NULL);

COMMIT;
