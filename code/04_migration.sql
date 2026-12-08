-- ShelfKeeper: 04_migration.sql — Safe Live Schema Evolution & Performance Indexes
-- Adds schema_migrations tracking, item maintenance logs, an optional shelf_location column,
-- and targeted composite indexes without dropping or rewriting existing user data.

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- 1. Track applied migrations idempotently
CREATE TABLE IF NOT EXISTS schema_migrations (
    version     TEXT PRIMARY KEY,
    description TEXT NOT NULL,
    applied_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

-- 2. Additive column change (nullable or defaulted — safe on live tables)
ALTER TABLE items ADD COLUMN shelf_location TEXT NOT NULL DEFAULT 'UNASSIGNED';

-- 3. Backfill shelf locations by category
UPDATE items
SET shelf_location = CASE category_id
    WHEN 1 THEN 'Aisle A - Books'
    WHEN 2 THEN 'Aisle B - Power Cage'
    WHEN 3 THEN 'Aisle C - Pegboard'
    WHEN 4 THEN 'Aisle D - Gear Rack'
    ELSE 'UNASSIGNED'
END;

-- 4. New table for tracking tool inspection & repair history
CREATE TABLE IF NOT EXISTS maintenance_logs (
    log_id         INTEGER PRIMARY KEY,
    item_id        INTEGER NOT NULL REFERENCES items(item_id) ON DELETE CASCADE,
    logged_at      TEXT    NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    action_taken   TEXT    NOT NULL,
    cost_cents     INTEGER NOT NULL DEFAULT 0 CHECK (cost_cents >= 0)
);

INSERT INTO maintenance_logs (item_id, logged_at, action_taken, cost_cents)
VALUES (7, '2026-11-20T13:00:00Z', 'Replaced blade guard spring and tested brake', 1850);

-- 5. Composite & partial indexes to accelerate operational reports
CREATE INDEX IF NOT EXISTS idx_loans_member_checkout
    ON loans(member_id, checked_out_at DESC);

CREATE INDEX IF NOT EXISTS idx_loans_open_due
    ON loans(due_at)
    WHERE returned_at IS NULL;

CREATE INDEX IF NOT EXISTS idx_fines_unpaid_member
    ON fines(member_id)
    WHERE paid_at IS NULL;

INSERT INTO schema_migrations (version, description)
VALUES ('20261201_001', 'Add shelf_location, maintenance_logs, and reporting indexes');

COMMIT;
