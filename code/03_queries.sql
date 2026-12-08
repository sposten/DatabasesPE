-- ShelfKeeper: 03_queries.sql — Operational & Reporting Queries
-- Anchored to reference timestamp '2026-12-01T12:00:00Z' for deterministic results.

PRAGMA foreign_keys = ON;
.headers on
.mode column

-- Query 1: Currently available items (not in repair/retired, and no open loan)
SELECT
    i.sku,
    i.title,
    c.name AS category,
    i.condition
FROM items AS i
JOIN categories AS c ON c.category_id = i.category_id
LEFT JOIN loans AS l
    ON l.item_id = i.item_id
   AND l.returned_at IS NULL
WHERE i.condition NOT IN ('repair', 'retired')
  AND l.loan_id IS NULL
ORDER BY c.name, i.sku;

-- Query 2: Overdue loans as of 2026-12-01T12:00:00Z with estimated accrued fine
SELECT
    l.loan_id,
    m.full_name AS member,
    i.sku,
    i.title,
    l.due_at,
    CAST(julianday('2026-12-01T12:00:00Z') - julianday(l.due_at) AS INTEGER) AS days_overdue,
    printf('$%.2f',
        (CAST(julianday('2026-12-01T12:00:00Z') - julianday(l.due_at) AS INTEGER) * c.daily_fine_cents) / 100.0
    ) AS est_fine
FROM loans AS l
JOIN items AS i      ON i.item_id = l.item_id
JOIN categories AS c ON c.category_id = i.category_id
JOIN members AS m    ON m.member_id = l.member_id
WHERE l.returned_at IS NULL
  AND l.due_at < '2026-12-01T12:00:00Z'
ORDER BY days_overdue DESC;

-- Query 3: Top items by loan count within each category (CTE + Window Function)
WITH loan_counts AS (
    SELECT
        c.name AS category,
        i.sku,
        i.title,
        COUNT(l.loan_id) AS total_loans
    FROM items AS i
    JOIN categories AS c ON c.category_id = i.category_id
    LEFT JOIN loans AS l ON l.item_id = i.item_id
    GROUP BY c.name, i.sku, i.title
),
ranked AS (
    SELECT
        category,
        sku,
        title,
        total_loans,
        DENSE_RANK() OVER (
            PARTITION BY category
            ORDER BY total_loans DESC, sku ASC
        ) AS cat_rank
    FROM loan_counts
)
SELECT category, cat_rank, sku, title, total_loans
FROM ranked
WHERE cat_rank <= 2
ORDER BY category, cat_rank, sku;

-- Query 4: Member activity summary (pre-aggregated CTEs avoid join fan-out!)
WITH loan_stats AS (
    SELECT
        member_id,
        COUNT(*) AS total_loans,
        COUNT(CASE WHEN returned_at IS NULL THEN 1 END) AS open_loans
    FROM loans
    GROUP BY member_id
),
fine_stats AS (
    SELECT
        member_id,
        SUM(CASE WHEN paid_at IS NULL THEN amount_cents ELSE 0 END) AS unpaid_cents
    FROM fines
    GROUP BY member_id
)
SELECT
    m.full_name,
    m.status,
    COALESCE(ls.total_loans, 0) AS total_loans,
    COALESCE(ls.open_loans, 0)  AS open_loans,
    printf('$%.2f', COALESCE(fs.unpaid_cents, 0) / 100.0) AS unpaid_fines
FROM members AS m
LEFT JOIN loan_stats AS ls ON ls.member_id = m.member_id
LEFT JOIN fine_stats AS fs ON fs.member_id = m.member_id
ORDER BY total_loans DESC, m.full_name;
