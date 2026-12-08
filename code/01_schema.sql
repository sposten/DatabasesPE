-- ShelfKeeper: Community Book & Tool Lending Library
-- 01_schema.sql — Core 3NF Schema (SQLite 3.35+ / 3.54+)
-- Note: SQLite requires enabling foreign key enforcement per connection.

PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;

CREATE TABLE IF NOT EXISTS categories (
    category_id      INTEGER PRIMARY KEY,
    name             TEXT    NOT NULL UNIQUE,
    loan_days        INTEGER NOT NULL CHECK (loan_days BETWEEN 1 AND 30),
    daily_fine_cents INTEGER NOT NULL CHECK (daily_fine_cents >= 0)
);

CREATE TABLE IF NOT EXISTS members (
    member_id  INTEGER PRIMARY KEY,
    full_name  TEXT NOT NULL,
    email      TEXT NOT NULL UNIQUE,
    phone      TEXT,
    joined_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    status     TEXT NOT NULL DEFAULT 'active'
               CHECK (status IN ('active', 'suspended', 'closed'))
);

CREATE TABLE IF NOT EXISTS items (
    item_id                INTEGER PRIMARY KEY,
    sku                    TEXT    NOT NULL UNIQUE,
    title                  TEXT    NOT NULL,
    category_id            INTEGER NOT NULL REFERENCES categories(category_id) ON DELETE RESTRICT,
    replacement_cost_cents INTEGER NOT NULL CHECK (replacement_cost_cents >= 0),
    condition              TEXT    NOT NULL DEFAULT 'good'
                           CHECK (condition IN ('excellent', 'good', 'fair', 'repair', 'retired')),
    acquired_date          TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS loans (
    loan_id        INTEGER PRIMARY KEY,
    item_id        INTEGER NOT NULL REFERENCES items(item_id) ON DELETE RESTRICT,
    member_id      INTEGER NOT NULL REFERENCES members(member_id) ON DELETE RESTRICT,
    checked_out_at TEXT    NOT NULL,
    due_at         TEXT    NOT NULL,
    returned_at    TEXT,
    CHECK (due_at >= checked_out_at),
    CHECK (returned_at IS NULL OR returned_at >= checked_out_at)
);

-- Database-level guarantee: an item can have at most ONE open (unreturned) loan at a time.
CREATE UNIQUE INDEX IF NOT EXISTS idx_loans_one_active_per_item
    ON loans(item_id)
    WHERE returned_at IS NULL;

CREATE TABLE IF NOT EXISTS reservations (
    reservation_id INTEGER PRIMARY KEY,
    item_id        INTEGER NOT NULL REFERENCES items(item_id) ON DELETE CASCADE,
    member_id      INTEGER NOT NULL REFERENCES members(member_id) ON DELETE CASCADE,
    created_at     TEXT    NOT NULL,
    expires_at     TEXT    NOT NULL,
    status         TEXT    NOT NULL DEFAULT 'waiting'
                   CHECK (status IN ('waiting', 'fulfilled', 'cancelled', 'expired')),
    CHECK (expires_at > created_at)
);

CREATE TABLE IF NOT EXISTS fines (
    fine_id      INTEGER PRIMARY KEY,
    loan_id      INTEGER NOT NULL REFERENCES loans(loan_id) ON DELETE RESTRICT,
    member_id    INTEGER NOT NULL REFERENCES members(member_id) ON DELETE RESTRICT,
    amount_cents INTEGER NOT NULL CHECK (amount_cents > 0),
    reason       TEXT    NOT NULL,
    assessed_at  TEXT    NOT NULL,
    paid_at      TEXT,
    CHECK (paid_at IS NULL OR paid_at >= assessed_at)
);
