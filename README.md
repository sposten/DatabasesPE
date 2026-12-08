# DatabasesPE — The "Pro Enough" Guide to Creating & Managing Databases

A friendly, zero-gatekeeping, deeply practical guide to designing schemas, writing real SQL, tuning slow queries, and operating databases reliably in production with **PostgreSQL 19**, **SQLite 3.55**, and **DuckDB 2.0**.

## Files in This Repository

- **[`pro-enough-databases-guide.md`](pro-enough-databases-guide.md)** — Full Markdown source (34 sections across 6 parts, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, and hands-on exercises).
- **[`pro-enough-databases-guide.html`](pro-enough-databases-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-databases-guide.pdf`](pro-enough-databases-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/`](code/)** — Complete, verified SQL scripts for the **ShelfKeeper** community lending library running project (`01_schema.sql`, `02_seed.sql`, `03_queries.sql`, `04_migration.sql`).

## What's Inside

1. **Part 1: What a Database Really Is & Choosing the Right One (§1–§6)** — Why databases beat flat files (90-second history from Apollo IMS and Codd's 1970 paper to Postgres, SQLite & DuckDB), when to graduate from spreadsheets, navigating relational/document/key-value/OLAP/vector engines without hype, zero-friction SQLite & PostgreSQL 19 labs, data types & three-valued `NULL` logic, and keys, constraints & UUIDv7.
2. **Part 2: Data Modeling & Designing Clean Schemas (§7–§11)** — Entities, cardinality & ERDs, painless 1NF–3NF normalization (and when denormalization makes sense), naming, UTC `TIMESTAMPTZ`, exact integer-cent/NUMERIC money & soft deletes vs. audit logs, `JSONB` done right, and zero-downtime Expand-and-Contract migrations.
3. **Part 3: Mastering Everyday SQL (§12–§18)** — SQL's real execution order & keyset pagination, safe writes (`RETURNING`, `ON CONFLICT` upserts, `SELECT`-before-`DELETE`), row-matching joins without Venn diagram confusion, aggregations & `FILTER (WHERE ...)`, CTEs & recursive CTEs, window functions (`ROW_NUMBER`, `DENSE_RANK`, `LAG`, running totals), and views & materialized views.
4. **Part 4: Performance, Integrity & Production Operations (§19–§24)** — ACID transactions & savepoints, MVCC, isolation levels, deadlocks & `SELECT ... FOR UPDATE`, B-tree & partial/composite/GIN indexes, reading `EXPLAIN (ANALYZE, BUFFERS)`, logical dumps & Point-in-Time Recovery (PITR) with tested restores, and killing SQL injection with parameterized queries & least-privilege roles.
5. **Part 5: Running Project — Building & Operating "ShelfKeeper" (§25–§30)** — Step-by-step verified walkthrough building a 6-table lending library in SQLite (with Postgres notes): designing the 3NF schema, seeding realistic data, running overdue/popularity/fan-out-safe reports, preventing double-loans with partial unique indexes, tuning `SCAN` to `SEARCH` with `EXPLAIN QUERY PLAN`, migrating live tables, and running a full disaster-and-restore drill.
6. **Part 6: Real-World Production Habits & Troubleshooting (§31–§34)** — Drivers vs. ORMs, solving N+1 queries, `PgBouncer` connection pooling, `VACUUM`/`ANALYZE`, monitoring & the honest scaling ladder, testing with real containers & using AI assistants safely with SQL, and a symptom-to-action **"My Database Is Slow, Locked, or Broken"** troubleshooting playbook.
7. **Appendices A–D** — Databases & SQL Cheat Sheet, complete A–Z Glossary, Where to Learn More, and Worked Answers to the Try It Yourself Exercises.

## Build

Regenerate the SVG figures and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-databases-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-databases-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
