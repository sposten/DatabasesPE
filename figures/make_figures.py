#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for The "Pro Enough" Guide to Creating & Managing Databases.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_BG = "#eff6ff"
GREEN = "#16a34a"
GREEN_BG = "#f0fdf4"
RED = "#dc2626"
RED_BG = "#fef2f2"
AMBER = "#d97706"
AMBER_BG = "#fffbeb"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .mono {{ font-family: {MONO}; }}\n"
        f"      .title {{ font-size: 14px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sub {{ font-size: 11.5px; font-weight: 700; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11px; font-weight: 600; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 10.5px; fill: {SLATE}; }}\n"
        f"      .cell {{ font-size: 10px; fill: {INK}; }}\n"
        f"      .hdr {{ font-size: 10px; font-weight: 700; fill: #ffffff; }}\n"
        f"    </style>\n"
        f'    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def draw_table(
    parts: list[str],
    x: int,
    y: int,
    title: str,
    headers: list[str],
    col_widths: list[int],
    rows: list[list[str]],
    hdr_color: str = INK,
    row_h: int = 22,
    highlights: dict[tuple[int, int], tuple[str, str]] | None = None,
) -> int:
    """Draw a crisp data table and return its bottom y coordinate."""
    total_w = sum(col_widths)
    highlights = highlights or {}
    # Table title banner
    if title:
        parts.append(
            f'<text x="{x}" y="{y - 6}" font-size="11" font-weight="700" fill="{hdr_color}">{escape(title)}</text>'
        )
    # Header row
    parts.append(
        f'<rect x="{x}" y="{y}" width="{total_w}" height="{row_h}" rx="4" fill="{hdr_color}"/>'
    )
    parts.append(
        f'<rect x="{x}" y="{y + row_h - 4}" width="{total_w}" height="4" fill="{hdr_color}"/>'
    )
    cx = x
    for htxt, cw in zip(headers, col_widths):
        parts.append(
            f'<text x="{cx + 6}" y="{y + 15}" class="hdr">{escape(htxt)}</text>'
        )
        cx += cw

    # Data rows
    cy = y + row_h
    for r_idx, row in enumerate(rows):
        bg = "#ffffff" if r_idx % 2 == 0 else LIGHT_BG
        parts.append(
            f'<rect x="{x}" y="{cy}" width="{total_w}" height="{row_h}" fill="{bg}" stroke="{BORDER}" stroke-width="0.8"/>'
        )
        cx = x
        for c_idx, (val, cw) in enumerate(zip(row, col_widths)):
            if (r_idx, c_idx) in highlights:
                hbg, hfg = highlights[(r_idx, c_idx)]
                parts.append(
                    f'<rect x="{cx + 1}" y="{cy + 1}" width="{cw - 2}" height="{row_h - 2}" fill="{hbg}"/>'
                )
                parts.append(
                    f'<text x="{cx + 6}" y="{cy + 15}" font-size="10" font-weight="700" fill="{hfg}">{escape(val)}</text>'
                )
            else:
                parts.append(
                    f'<text x="{cx + 6}" y="{cy + 15}" class="cell">{escape(val)}</text>'
                )
            if c_idx > 0:
                parts.append(
                    f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + row_h}" stroke="{BORDER}" stroke-width="0.6"/>'
                )
            cx += cw
        cy += row_h
    return cy


def fig01_spreadsheet_vs_db() -> str:
    """Spreadsheets (duplicated flat rows & anomalies) vs Relational Database (PK/FK integrity)."""
    w, h = 760, 355
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Spreadsheets vs. Relational Databases: Why Structure Prevents Silent Data Bugs</text>')

    # Left card: Flat Spreadsheet
    parts.append(f'<rect x="16" y="42" width="354" height="296" rx="8" fill="{RED_BG}" stroke="#fecaca" stroke-width="1.2"/>')
    parts.append(f'<text x="28" y="64" font-size="12" font-weight="700" fill="{RED}">A. Flat Spreadsheet (Copy-Paste Duplication)</text>')
    parts.append(f'<text x="28" y="80" class="sm">Member details repeated on every single checkout row</text>')

    draw_table(
        parts,
        x=26,
        y=106,
        title="lending_sheet_FINAL_v3.xlsx",
        headers=["Loan", "Member", "Email", "Item"],
        col_widths=[36, 76, 142, 80],
        rows=[
            ["101", "Maya Chen", "maya@example.com", "Hammer Drill"],
            ["102", "Maya Chen", "maya@exmple.com", "Pull Saw"],
            ["103", "Maya C.", "maya2@example.com", "Dutch Oven"],
            ["104", "Devon B.", "devon@example.com", "TBD??"],
        ],
        hdr_color=RED,
        highlights={
            (1, 2): ("#fee2e2", RED),
            (2, 1): ("#fee2e2", RED),
            (2, 2): ("#fee2e2", RED),
            (3, 3): ("#fef3c7", AMBER),
        },
    )

    # Callout bullets on left
    parts.append(f'<rect x="26" y="226" width="334" height="98" rx="6" fill="#ffffff" stroke="#fecaca" stroke-width="1"/>')
    parts.append(f'<text x="36" y="245" font-size="10.5" font-weight="700" fill="{RED}">What quietly breaks at 500+ rows:</text>')
    parts.append(f'<text x="36" y="263" class="cell">- Update anomaly: Changing Maya&#39;s email misses older rows</text>')
    parts.append(f'<text x="36" y="280" class="cell">- Silent typos: &quot;exmple.com&quot; &amp; &quot;Maya C.&quot; split one person in two</text>')
    parts.append(f'<text x="36" y="297" class="cell">- No guardrails: Anyone can type &quot;TBD??&quot; or overwrite a date</text>')
    parts.append(f'<text x="36" y="314" class="cell">- Concurrency clash: Two editors save over each other</text>')

    # Right card: Relational Database
    parts.append(f'<rect x="390" y="42" width="354" height="296" rx="8" fill="{GREEN_BG}" stroke="#bbf7d0" stroke-width="1.2"/>')
    parts.append(f'<text x="402" y="64" font-size="12" font-weight="700" fill="{GREEN}">B. Relational Database (Single Source of Truth)</text>')
    parts.append(f'<text x="402" y="80" class="sm">Store each fact ONCE; link tables with Primary &amp; Foreign Keys</text>')

    draw_table(
        parts,
        x=402,
        y=104,
        title="members (PK: member_id)",
        headers=["member_id", "full_name", "email (UNIQUE)"],
        col_widths=[74, 98, 158],
        rows=[
            ["1", "Maya Chen", "maya2@example.com"],
            ["2", "Devon Brooks", "devon@example.com"],
        ],
        hdr_color=BLUE,
        highlights={
            (0, 0): (BLUE_BG, BLUE),
            (1, 0): (BLUE_BG, BLUE),
        },
    )

    draw_table(
        parts,
        x=402,
        y=194,
        title="loans (FK: member_id -> members.member_id)",
        headers=["loan_id", "member_id", "item_sku", "due_at"],
        col_widths=[56, 72, 82, 120],
        rows=[
            ["101", "1", "PT-001", "2026-10-23"],
            ["102", "1", "HT-002", "2026-11-19"],
            ["103", "1", "KC-001", "2026-11-28"],
        ],
        hdr_color=GREEN,
        highlights={
            (0, 1): (BLUE_BG, BLUE),
            (1, 1): (BLUE_BG, BLUE),
            (2, 1): (BLUE_BG, BLUE),
        },
    )

    # FK arrow from loans.member_id to members.member_id routed cleanly around the left edge
    parts.append(
        f'<path d="M 488 228 L 488 206 C 488 190, 420 190, 396 176 C 392 172, 392 140, 401 137" fill="none" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrowBlue)"/>'
    )

    # Bottom takeaway strip on right
    parts.append(f'<rect x="402" y="290" width="330" height="36" rx="6" fill="#ffffff" stroke="#bbf7d0" stroke-width="1"/>')
    parts.append(f'<text x="412" y="306" font-size="10.5" font-weight="700" fill="{GREEN}">Enforced by the engine automatically:</text>')
    parts.append(f'<text x="412" y="320" class="cell">1 update fixes all loans; invalid IDs or bad dates are rejected.</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig02_normalization_1nf_3nf() -> str:
    """Unnormalized table split step-by-step into 1NF -> 2NF -> 3NF tables."""
    w, h = 760, 410
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Normalization Without the Fog: Turning One Messy Table Into Clean 3NF</text>')

    # Stage 0: Unnormalized
    parts.append(f'<rect x="18" y="42" width="724" height="92" rx="8" fill="{RED_BG}" stroke="#fecaca" stroke-width="1"/>')
    parts.append(f'<text x="30" y="60" font-size="11.5" font-weight="700" fill="{RED}">0NF (Unnormalized) — Repeating comma-separated lists &amp; mixed concepts in one table</text>')
    draw_table(
        parts,
        x=30,
        y=72,
        title="",
        headers=["order_id", "customer_name", "customer_city", "items_ordered", "unit_prices"],
        col_widths=[64, 116, 108, 252, 160],
        rows=[
            ["501", "Maya Chen", "Portland", "Drill Bit Set, Safety Glasses", "18.00, 12.00"],
            ["502", "Maya Chen", "Portland", "Work Gloves", "15.00"],
        ],
        hdr_color=RED,
        row_h=20,
        highlights={(0, 3): ("#fee2e2", RED), (0, 4): ("#fee2e2", RED)},
    )

    # Arrow down to 1NF
    parts.append(f'<line x1="380" y1="134" x2="380" y2="156" stroke="{SLATE}" stroke-width="2" marker-end="url(#arrowSlate)"/>')
    parts.append(f'<rect x="392" y="136" width="278" height="18" rx="4" fill="{AMBER_BG}" stroke="#fde68a" stroke-width="0.8"/>')
    parts.append(f'<text x="400" y="149" font-size="10" font-weight="700" fill="{AMBER}">1NF: One atomic value per cell (split comma lists into rows)</text>')

    # Stage 1: 1NF
    parts.append(f'<rect x="18" y="160" width="724" height="106" rx="8" fill="{AMBER_BG}" stroke="#fde68a" stroke-width="1"/>')
    parts.append(f'<text x="30" y="177" font-size="11.5" font-weight="700" fill="{AMBER}">1NF — Atomic cells, but customer_city &amp; unit_price still repeat across lines</text>')
    draw_table(
        parts,
        x=30,
        y=186,
        title="",
        headers=["order_id (PK)", "item_id (PK)", "customer_name", "customer_city", "item_name", "unit_price"],
        col_widths=[90, 82, 118, 106, 194, 110],
        rows=[
            ["501", "10", "Maya Chen", "Portland", "Drill Bit Set", "18.00"],
            ["501", "11", "Maya Chen", "Portland", "Safety Glasses", "12.00"],
            ["502", "12", "Maya Chen", "Portland", "Work Gloves", "15.00"],
        ],
        hdr_color=AMBER,
        row_h=20,
        highlights={(0, 2): ("#fef3c7", AMBER), (1, 2): ("#fef3c7", AMBER), (2, 2): ("#fef3c7", AMBER)},
    )

    # Arrow down to 2NF & 3NF
    parts.append(f'<line x1="380" y1="266" x2="380" y2="290" stroke="{GREEN}" stroke-width="2" marker-end="url(#arrowGreen)"/>')
    parts.append(f'<rect x="392" y="269" width="346" height="18" rx="4" fill="{GREEN_BG}" stroke="#bbf7d0" stroke-width="0.8"/>')
    parts.append(f'<text x="400" y="282" font-size="10" font-weight="700" fill="{GREEN}">2NF + 3NF: Every column depends on the key, the whole key, nothing else</text>')

    # Stage 3: Clean 3NF (4 clean tables)
    parts.append(f'<rect x="18" y="294" width="724" height="104" rx="8" fill="{GREEN_BG}" stroke="#bbf7d0" stroke-width="1.2"/>')

    draw_table(
        parts, x=28, y=316, title="customers",
        headers=["cust_id", "name", "city"],
        col_widths=[50, 68, 52],
        rows=[["1", "Maya", "Portland"]],
        hdr_color=BLUE, row_h=20,
        highlights={(0, 0): (BLUE_BG, BLUE)},
    )

    draw_table(
        parts, x=214, y=316, title="orders",
        headers=["order_id", "cust_id (FK)"],
        col_widths=[58, 72],
        rows=[["501", "1"], ["502", "1"]],
        hdr_color=GREEN, row_h=20,
        highlights={(0, 0): (GREEN_BG, GREEN), (0, 1): (BLUE_BG, BLUE), (1, 1): (BLUE_BG, BLUE)},
    )

    draw_table(
        parts, x=362, y=316, title="order_items (junction)",
        headers=["order_id", "item_id", "qty"],
        col_widths=[56, 54, 34],
        rows=[["501", "10", "1"], ["501", "11", "1"], ["502", "12", "1"]],
        hdr_color=INK, row_h=18,
    )

    draw_table(
        parts, x=524, y=316, title="products",
        headers=["item_id", "item_name", "price"],
        col_widths=[50, 108, 48],
        rows=[["10", "Drill Bit Set", "18.00"], ["11", "Safety Glasses", "12.00"], ["12", "Work Gloves", "15.00"]],
        hdr_color=BLUE, row_h=18,
    )

    # Arrows connecting 3NF tables
    parts.append(f'<line x1="214" y1="346" x2="201" y2="346" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrowBlue)"/>')
    parts.append(f'<line x1="362" y1="346" x2="347" y2="346" stroke="{GREEN}" stroke-width="1.8" marker-end="url(#arrowGreen)"/>')
    parts.append(f'<line x1="506" y1="346" x2="521" y2="346" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrowBlue)"/>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig03_sql_joins_visual() -> str:
    """Row-matching visual for INNER, LEFT, RIGHT, and FULL OUTER JOIN (no misleading Venn diagrams)."""
    w, h = 760, 420
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">How SQL Joins Actually Work: Row Matching (Better Than Venn Diagrams)</text>')
    parts.append('<text x="20" y="43" class="sm">Joining members (A) to open_loans (B) ON A.id = B.member_id. Unmatched sides become NULL.</text>')

    # Top source tables A and B
    draw_table(
        parts, x=120, y=68, title="Table A: members",
        headers=["id", "name"],
        col_widths=[45, 130],
        rows=[["1", "Maya"], ["2", "Devon"], ["3", "Sam (no loan)"]],
        hdr_color=BLUE, row_h=20,
        highlights={(0, 0): (BLUE_BG, BLUE), (1, 0): (BLUE_BG, BLUE)},
    )

    draw_table(
        parts, x=450, y=68, title="Table B: open_loans",
        headers=["member_id", "item"],
        col_widths=[72, 135],
        rows=[["1", "Hammer Drill"], ["2", "Pull Saw"], ["99", "Orphan Row*"]],
        hdr_color=GREEN, row_h=20,
        highlights={(0, 0): (GREEN_BG, GREEN), (1, 0): (GREEN_BG, GREEN), (2, 0): (AMBER_BG, AMBER)},
    )

    # Matching lines between A and B
    parts.append(f'<line x1="298" y1="98" x2="447" y2="98" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    parts.append(f'<line x1="298" y1="118" x2="447" y2="118" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    parts.append(f'<text x="372" y="93" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">matches (id=1)</text>')
    parts.append(f'<text x="372" y="113" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">matches (id=2)</text>')
    parts.append(f'<text x="372" y="140" text-anchor="middle" font-size="10" fill="{MUTED}">id=3 &amp; id=99 have no partner</text>')

    # 2x2 grid of Join Results
    # 1. INNER JOIN
    parts.append(f'<rect x="18" y="164" width="354" height="114" rx="7" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    draw_table(
        parts, x=28, y=188, title="INNER JOIN (only rows matching in BOTH tables)",
        headers=["A.id", "A.name", "B.member_id", "B.item"],
        col_widths=[45, 92, 82, 115],
        rows=[
            ["1", "Maya", "1", "Hammer Drill"],
            ["2", "Devon", "2", "Pull Saw"],
        ],
        hdr_color=INK, row_h=20,
    )

    # 2. LEFT JOIN
    parts.append(f'<rect x="388" y="164" width="354" height="114" rx="7" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    draw_table(
        parts, x=398, y=188, title="LEFT JOIN (ALL rows from A + matches from B)",
        headers=["A.id", "A.name", "B.member_id", "B.item"],
        col_widths=[45, 92, 82, 115],
        rows=[
            ["1", "Maya", "1", "Hammer Drill"],
            ["2", "Devon", "2", "Pull Saw"],
            ["3", "Sam", "NULL", "NULL"],
        ],
        hdr_color=BLUE, row_h=20,
        highlights={(2, 2): (AMBER_BG, AMBER), (2, 3): (AMBER_BG, AMBER)},
    )

    # 3. RIGHT JOIN
    parts.append(f'<rect x="18" y="290" width="354" height="116" rx="7" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    draw_table(
        parts, x=28, y=314, title="RIGHT JOIN (ALL rows from B + matches from A)",
        headers=["A.id", "A.name", "B.member_id", "B.item"],
        col_widths=[45, 92, 82, 115],
        rows=[
            ["1", "Maya", "1", "Hammer Drill"],
            ["2", "Devon", "2", "Pull Saw"],
            ["NULL", "NULL", "99", "Orphan Row*"],
        ],
        hdr_color=GREEN, row_h=20,
        highlights={(2, 0): (AMBER_BG, AMBER), (2, 1): (AMBER_BG, AMBER)},
    )

    # 4. FULL OUTER JOIN
    parts.append(f'<rect x="388" y="290" width="354" height="116" rx="7" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>')
    draw_table(
        parts, x=398, y=314, title="FULL OUTER JOIN (ALL rows from BOTH sides)",
        headers=["A.id", "A.name", "B.member_id", "B.item"],
        col_widths=[45, 92, 82, 115],
        rows=[
            ["1", "Maya", "1", "Hammer Drill"],
            ["2", "Devon", "2", "Pull Saw"],
            ["3", "Sam", "NULL", "NULL"],
            ["NULL", "NULL", "99", "Orphan Row*"],
        ],
        hdr_color=SLATE, row_h=17,
        highlights={
            (2, 2): (AMBER_BG, AMBER), (2, 3): (AMBER_BG, AMBER),
            (3, 0): (AMBER_BG, AMBER), (3, 1): (AMBER_BG, AMBER),
        },
    )

    return svg_wrap(w, h, "\n  ".join(parts))


def fig04_btree_index_lookup() -> str:
    """Full Table Scan O(n) vs B-Tree Index Lookup O(log n)."""
    w, h = 760, 355
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Full Table Scan O(n) vs. B-Tree Index Lookup O(log n)</text>')
    parts.append('<text x="20" y="42" class="sm">Query: SELECT * FROM members WHERE member_id = 4281;  (on a 1,000,000-row table)</text>')

    # Top panel: Full Table Scan
    parts.append(f'<rect x="18" y="56" width="724" height="92" rx="8" fill="{RED_BG}" stroke="#fecaca" stroke-width="1"/>')
    parts.append(f'<text x="30" y="75" font-size="11.5" font-weight="700" fill="{RED}">A. Without an Index: Sequential / Full Table Scan — O(n)</text>')
    parts.append(f'<text x="30" y="91" class="sm">Engine reads every single disk page from start to finish checking if member_id = 4281</text>')

    pages = ["Page 1\n(1..250)", "Page 2\n(251..500)", "Page 3\n(501..750)", "...", "Page 18\n(4251..4500)", "...", "Page 4000\n(999k..1M)"]
    px = 30
    for idx, label in enumerate(pages):
        bw = 92 if label != "..." else 40
        is_hit = idx == 4
        fill = GREEN_BG if is_hit else "#ffffff"
        stroke = GREEN if is_hit else "#fca5a5"
        sw = "2" if is_hit else "1"
        parts.append(f'<rect x="{px}" y="100" width="{bw}" height="38" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        lines = label.split("\n")
        if len(lines) == 1:
            parts.append(f'<text x="{px + bw/2}" y="123" text-anchor="middle" font-size="11" font-weight="700" fill="{SLATE}">{lines[0]}</text>')
        else:
            col = GREEN if is_hit else INK
            parts.append(f'<text x="{px + bw/2}" y="116" text-anchor="middle" font-size="10" font-weight="700" fill="{col}">{lines[0]}</text>')
            parts.append(f'<text x="{px + bw/2}" y="130" text-anchor="middle" font-size="10" fill="{SLATE}">{lines[1]}</text>')
        if idx < len(pages) - 1:
            parts.append(f'<line x1="{px + bw + 2}" y1="119" x2="{px + bw + 12}" y2="119" stroke="{RED}" stroke-width="1.5" marker-end="url(#arrowRed)"/>')
        px += bw + 14

    # Bottom panel: B-Tree Index Lookup
    parts.append(f'<rect x="18" y="162" width="724" height="178" rx="8" fill="{GREEN_BG}" stroke="#bbf7d0" stroke-width="1.2"/>')
    parts.append(f'<text x="30" y="182" font-size="11.5" font-weight="700" fill="{GREEN}">B. With a B-Tree Index: Logarithmic Tree Traversal — O(log n)  (3-4 page reads for 1M rows!)</text>')

    # Root Node
    parts.append(f'<rect x="275" y="194" width="210" height="32" rx="6" fill="{BLUE}" />')
    parts.append('<text x="380" y="208" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">Root Page (Level 0)</text>')
    parts.append('<text x="380" y="221" text-anchor="middle" font-size="10" fill="#dbeafe">&lt; 5000   |   5000..500000   |   &gt; 500000</text>')

    # Branch Nodes
    branches = [
        (70, "Branch A", "1 .. 4999", True),
        (295, "Branch B", "5000 .. 500000", False),
        (520, "Branch C", "500001 .. 1000000", False),
    ]
    for bx, btitle, brange, active in branches:
        fill = BLUE_BG if active else "#ffffff"
        stroke = BLUE if active else BORDER
        sw = "2" if active else "1"
        parts.append(f'<rect x="{bx}" y="246" width="170" height="32" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        parts.append(f'<text x="{bx + 85}" y="260" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE if active else SLATE}">{btitle} (Level 1)</text>')
        parts.append(f'<text x="{bx + 85}" y="273" text-anchor="middle" font-size="10" fill="{INK if active else MUTED}">{brange}</text>')

    # Arrows from Root to Branches
    parts.append(f'<line x1="320" y1="226" x2="180" y2="245" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#arrowBlue)"/>')
    parts.append(f'<line x1="380" y1="226" x2="380" y2="245" stroke="{BORDER}" stroke-width="1.2" marker-end="url(#arrowSlate)"/>')
    parts.append(f'<line x1="440" y1="226" x2="580" y2="245" stroke="{BORDER}" stroke-width="1.2" marker-end="url(#arrowSlate)"/>')

    # Leaf Page + Heap Jump
    parts.append(f'<rect x="40" y="296" width="230" height="34" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>')
    parts.append(f'<text x="155" y="311" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">Leaf Page (Level 2 — sorted keys)</text>')
    parts.append(f'<text x="155" y="324" text-anchor="middle" font-size="10" fill="{INK}">4280 | [4281 -&gt; Page 18, Slot 31] | 4282</text>')

    parts.append(f'<line x1="155" y1="278" x2="155" y2="294" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#arrowBlue)"/>')

    # Direct pointer to Heap Page 18
    parts.append(f'<line x1="270" y1="313" x2="380" y2="313" stroke="{GREEN}" stroke-width="2.2" marker-end="url(#arrowGreen)"/>')
    parts.append(f'<text x="325" y="306" text-anchor="middle" font-size="10" font-weight="700" fill="{GREEN}">Direct pointer</text>')

    parts.append(f'<rect x="385" y="296" width="335" height="34" rx="6" fill="#ffffff" stroke="{GREEN}" stroke-width="2"/>')
    parts.append(f'<text x="552" y="311" text-anchor="middle" font-size="10.5" font-weight="700" fill="{GREEN}">Table Heap Page 18, Slot 31 -&gt; Row Found!</text>')
    parts.append(f'<text x="552" y="324" text-anchor="middle" font-size="10" fill="{SLATE}">Total reads: 4 pages (~0.08 ms) instead of 4,000 pages</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig05_acid_transaction_timeline() -> str:
    """Concurrent checkout timeline: race condition without locks vs BEGIN + FOR UPDATE + COMMIT."""
    w, h = 760, 390
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Concurrent Checkouts: Why Transactions &amp; Row Locks Prevent Double-Booking</text>')
    parts.append('<text x="20" y="42" class="sm">Two members click &quot;Borrow Hammer Drill (PT-001)&quot; within 2 milliseconds of each other.</text>')

    # Left panel: No Transaction / No Lock (Broken)
    parts.append(f'<rect x="18" y="54" width="354" height="320" rx="8" fill="{RED_BG}" stroke="#fecaca" stroke-width="1.2"/>')
    parts.append(f'<text x="30" y="75" font-size="11.5" font-weight="700" fill="{RED}">A. Without Locking (Classic Race Condition)</text>')

    # Lifelines
    parts.append(f'<rect x="44" y="88" width="124" height="24" rx="5" fill="{INK}"/><text x="106" y="104" text-anchor="middle" class="hdr">Session A (Maya)</text>')
    parts.append(f'<rect x="224" y="88" width="124" height="24" rx="5" fill="{SLATE}"/><text x="286" y="104" text-anchor="middle" class="hdr">Session B (Sam)</text>')
    parts.append(f'<line x1="106" y1="112" x2="106" y2="328" stroke="#fca5a5" stroke-width="1.5" stroke-dasharray="4 3"/>')
    parts.append(f'<line x1="286" y1="112" x2="286" y2="328" stroke="#fca5a5" stroke-width="1.5" stroke-dasharray="4 3"/>')

    # Events left
    ev_left = [
        (36, 126, 144, "t1: SELECT status -> 'available'", "#ffffff", INK),
        (214, 160, 146, "t2: SELECT status -> 'available'!", "#fef3c7", AMBER),
        (36, 200, 144, "t3: INSERT loan for Maya", "#ffffff", INK),
        (214, 236, 146, "t4: INSERT loan for Sam", "#fee2e2", RED),
    ]
    for ex, ey, ew, txt, bg, col in ev_left:
        parts.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="28" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.1"/>')
        parts.append(f'<text x="{ex + ew/2}" y="{ey + 18}" text-anchor="middle" font-size="10" font-weight="600" fill="{col}">{escape(txt)}</text>')

    parts.append(f'<rect x="32" y="284" width="326" height="76" rx="6" fill="#ffffff" stroke="{RED}" stroke-width="1.4"/>')
    parts.append(f'<text x="44" y="303" font-size="11" font-weight="700" fill="{RED}">RESULT: CORRUPT DATA (DOUBLE-BOOKED)</text>')
    parts.append(f'<text x="44" y="320" class="cell">Both sessions saw &quot;available&quot; before either wrote.</text>')
    parts.append(f'<text x="44" y="336" class="cell">Now two people own the exact same physical drill!</text>')
    parts.append(f'<text x="44" y="352" class="cell">Zero SQL errors were raised unless constrained.</text>')

    # Right panel: ACID Transaction + Row Lock + Unique Constraint
    parts.append(f'<rect x="388" y="54" width="354" height="320" rx="8" fill="{GREEN_BG}" stroke="#bbf7d0" stroke-width="1.2"/>')
    parts.append(f'<text x="400" y="75" font-size="11.5" font-weight="700" fill="{GREEN}">B. Transaction + SELECT ... FOR UPDATE</text>')

    parts.append(f'<rect x="414" y="88" width="124" height="24" rx="5" fill="{BLUE}"/><text x="476" y="104" text-anchor="middle" class="hdr">Session A (Maya)</text>')
    parts.append(f'<rect x="594" y="88" width="124" height="24" rx="5" fill="{SLATE}"/><text x="656" y="104" text-anchor="middle" class="hdr">Session B (Sam)</text>')
    parts.append(f'<line x1="476" y1="112" x2="476" y2="328" stroke="#86efac" stroke-width="1.5" stroke-dasharray="4 3"/>')
    parts.append(f'<line x1="656" y1="112" x2="656" y2="328" stroke="#86efac" stroke-width="1.5" stroke-dasharray="4 3"/>')

    ev_right = [
        (402, 122, 152, "t1: BEGIN; FOR UPDATE (LOCKS)", BLUE_BG, BLUE),
        (580, 156, 152, "t2: BEGIN; FOR UPDATE (WAITS...)", AMBER_BG, AMBER),
        (402, 192, 152, "t3: INSERT loan; COMMIT;", GREEN_BG, GREEN),
        (580, 228, 152, "t4: Sees loan exists -> ROLLBACK", "#ffffff", SLATE),
    ]
    for ex, ey, ew, txt, bg, col in ev_right:
        parts.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="28" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<text x="{ex + ew/2}" y="{ey + 18}" text-anchor="middle" font-size="10" font-weight="700" fill="{col}">{escape(txt)}</text>')

    # Lock release arrow
    parts.append(f'<path d="M 554 206 L 578 238" fill="none" stroke="{GREEN}" stroke-width="1.8" marker-end="url(#arrowGreen)"/>')

    parts.append(f'<rect x="402" y="284" width="326" height="76" rx="6" fill="#ffffff" stroke="{GREEN}" stroke-width="1.4"/>')
    parts.append(f'<text x="414" y="303" font-size="11" font-weight="700" fill="{GREEN}">RESULT: 100% CONSISTENT INVENTORY</text>')
    parts.append(f'<text x="414" y="320" class="cell">Session B pauses briefly until Session A commits.</text>')
    parts.append(f'<text x="414" y="336" class="cell">Sam cleanly gets &quot;Already checked out - join waitlist?&quot;</text>')
    parts.append(f'<text x="414" y="352" class="cell">Bonus belt-and-suspenders: partial UNIQUE index.</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig06_query_execution_order() -> str:
    """Written SQL clause order vs actual database engine logical evaluation order."""
    w, h = 760, 395
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Why Your WHERE Clause Can&#39;t See SELECT Aliases: Written vs. Execution Order</text>')
    parts.append('<text x="20" y="42" class="sm">You type SELECT first, but the database engine runs SELECT fifth—after filtering and grouping are finished.</text>')

    # Column headings
    parts.append(f'<text x="155" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="{SLATE}">How You WRITE a Query</text>')
    parts.append(f'<text x="580" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">How the Engine EVALUATES It</text>')

    written = [
        ("1. SELECT", "Pick columns & create aliases", 4),
        ("2. FROM / JOIN", "Pick tables & combine rows", 0),
        ("3. WHERE", "Filter individual rows", 1),
        ("4. GROUP BY", "Bucket rows into groups", 2),
        ("5. HAVING", "Filter grouped buckets", 3),
        ("6. ORDER BY", "Sort final result rows", 5),
        ("7. LIMIT", "Keep top N rows", 6),
    ]

    exec_order = [
        ("Step 1: FROM / JOIN", "Load tables & match join keys", BLUE),
        ("Step 2: WHERE", "Drop rows that fail conditions", BLUE),
        ("Step 3: GROUP BY", "Collapse rows into summary groups", GREEN),
        ("Step 4: HAVING", "Filter groups (e.g. COUNT(*) > 2)", GREEN),
        ("Step 5: SELECT", "Compute expressions & aliases!", AMBER),
        ("Step 6: ORDER BY", "Sort output (aliases work here!)", INK),
        ("Step 7: LIMIT / OFFSET", "Slice final page of rows", INK),
    ]

    y0, bh, gap = 82, 34, 8
    # Draw left boxes
    for i, (kw, desc, target_idx) in enumerate(written):
        y = y0 + i * (bh + gap)
        is_sel = i == 0
        bg = AMBER_BG if is_sel else LIGHT_BG
        stroke = AMBER if is_sel else BORDER
        parts.append(f'<rect x="28" y="{y}" width="254" height="{bh}" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="{1.6 if is_sel else 1}"/>')
        parts.append(f'<text x="40" y="{y + 15}" font-size="11" font-weight="700" fill="{AMBER if is_sel else INK}" class="mono">{escape(kw)}</text>')
        parts.append(f'<text x="40" y="{y + 28}" class="sm">{escape(desc)}</text>')

        # Connecting bezier to execution order
        ly = y + bh / 2
        ry = y0 + target_idx * (bh + gap) + bh / 2
        col = AMBER if is_sel else (BLUE if target_idx in (0, 1) else BORDER)
        sw = "2.2" if is_sel else ("1.6" if target_idx in (0, 1) else "1.1")
        marker = "url(#arrowBlue)" if target_idx in (0, 1) else "url(#arrowSlate)"
        parts.append(
            f'<path d="M 282 {ly:.1f} C 350 {ly:.1f}, 370 {ry:.1f}, 422 {ry:.1f}" fill="none" stroke="{col}" stroke-width="{sw}" marker-end="{marker}"/>'
        )

    # Draw right boxes
    for j, (kw, desc, col) in enumerate(exec_order):
        y = y0 + j * (bh + gap)
        bg = AMBER_BG if j == 4 else (BLUE_BG if j in (0, 1) else (GREEN_BG if j in (2, 3) else "#ffffff"))
        parts.append(f'<rect x="428" y="{y}" width="304" height="{bh}" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="440" y="{y + 15}" font-size="11" font-weight="700" fill="{col}">{escape(kw)}</text>')
        parts.append(f'<text x="440" y="{y + 28}" class="cell">{escape(desc)}</text>')

    # Bottom callout bar
    parts.append(f'<rect x="28" y="370" width="704" height="20" rx="4" fill="{LIGHT_BG}"/>')
    parts.append(f'<text x="380" y="384" text-anchor="middle" font-size="10.2" font-weight="600" fill="{SLATE}">Practical rule: Aliases created in Step 5 (SELECT) work in ORDER BY (Step 6), but NOT in WHERE (Step 2)!</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def fig07_backup_pitr_architecture() -> str:
    """Logical pg_dump, Physical Base Backup + WAL Archiving (PITR), and 3-2-1 Tested Restore Loop."""
    w, h = 760, 385
    parts: list[str] = []

    parts.append('<text x="20" y="26" class="title">Database Backup &amp; Point-in-Time Recovery (PITR) Architecture</text>')
    parts.append('<text x="20" y="42" class="sm">Two complementary layers—plus the rule that matters most: a backup you never restored is just a wish.</text>')

    # Live Primary DB box
    parts.append(f'<rect x="20" y="60" width="166" height="190" rx="8" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.8"/>')
    parts.append(f'<text x="103" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="{BLUE}">Primary Database</text>')
    parts.append(f'<text x="103" y="100" text-anchor="middle" class="sm">(PostgreSQL 19)</text>')
    parts.append(f'<rect x="34" y="114" width="138" height="44" rx="5" fill="#ffffff" stroke="{BLUE}" stroke-width="1"/>')
    parts.append(f'<text x="103" y="133" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">Data Files (Heap)</text>')
    parts.append(f'<text x="103" y="148" text-anchor="middle" class="sm">Tables &amp; Indexes</text>')
    parts.append(f'<rect x="34" y="170" width="138" height="62" rx="5" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1"/>')
    parts.append(f'<text x="103" y="189" text-anchor="middle" font-size="10.5" font-weight="700" fill="{AMBER}">Write-Ahead Log</text>')
    parts.append(f'<text x="103" y="204" text-anchor="middle" class="sm">(WAL segments)</text>')
    parts.append(f'<text x="103" y="220" text-anchor="middle" font-size="10" fill="{SLATE}">Every change logged</text>')

    # Track 1: Logical Backup (pg_dump)
    parts.append(f'<rect x="234" y="60" width="506" height="72" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="248" y="80" font-size="11.5" font-weight="700" fill="{INK}">Layer 1: Logical Snapshot (pg_dump / sqlite3 .backup)</text>')
    parts.append(f'<text x="248" y="98" class="cell">Portable SQL/custom dump taken nightly. Great for major-version upgrades, staging</text>')
    parts.append(f'<text x="248" y="114" class="cell">copies, and single-table recovery. Limitation: loses writes made AFTER last dump.</text>')
    parts.append(f'<line x1="186" y1="96" x2="230" y2="96" stroke="{SLATE}" stroke-width="2" marker-end="url(#arrowSlate)"/>')

    # Track 2: Physical Base Backup + WAL Archiving (PITR)
    parts.append(f'<rect x="234" y="146" width="506" height="122" rx="8" fill="{GREEN_BG}" stroke="#86efac" stroke-width="1.3"/>')
    parts.append(f'<text x="248" y="166" font-size="11.5" font-weight="700" fill="{GREEN}">Layer 2: Physical Base Backup + WAL Archive (Point-in-Time Recovery)</text>')

    # Timeline inside PITR box
    parts.append(f'<rect x="248" y="178" width="112" height="44" rx="5" fill="#ffffff" stroke="{GREEN}" stroke-width="1.2"/>')
    parts.append(f'<text x="304" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="{GREEN}">Base Backup</text>')
    parts.append(f'<text x="304" y="211" text-anchor="middle" class="sm">Sun 02:00 UTC</text>')

    wal_x = 374
    for idx, wlbl in enumerate(["WAL 01", "WAL 02", "WAL 03"]):
        parts.append(f'<rect x="{wal_x}" y="182" width="56" height="36" rx="4" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1"/>')
        parts.append(f'<text x="{wal_x + 28}" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="{AMBER}">{wlbl}</text>')
        parts.append(f'<line x1="{wal_x - 12}" y1="200" x2="{wal_x - 2}" y2="200" stroke="{GREEN}" stroke-width="1.5" marker-end="url(#arrowGreen)"/>')
        wal_x += 68

    # Disaster marker!
    parts.append(f'<line x1="590" y1="176" x2="590" y2="226" stroke="{RED}" stroke-width="2.2" stroke-dasharray="3 2"/>')
    parts.append(f'<rect x="598" y="178" width="130" height="44" rx="5" fill="{RED_BG}" stroke="{RED}" stroke-width="1.2"/>')
    parts.append(f'<text x="663" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">14:32:18 Accident!</text>')
    parts.append(f'<text x="663" y="211" text-anchor="middle" font-size="10" fill="{RED}">DROP TABLE loans;</text>')

    parts.append(f'<text x="248" y="246" font-size="10.2" font-weight="700" fill="{GREEN}">PITR Recovery Target: 14:32:17 UTC (1 second BEFORE the accidental DROP)</text>')
    parts.append(f'<text x="248" y="260" class="sm">Replay Base Backup + WAL stream up to target timestamp -&gt; near-zero data loss!</text>')

    parts.append(f'<line x1="186" y1="202" x2="230" y2="202" stroke="{GREEN}" stroke-width="2" marker-end="url(#arrowGreen)"/>')

    # Bottom Bar: 3-2-1 Rule + Automated Restore Drill
    parts.append(f'<rect x="20" y="284" width="720" height="84" rx="8" fill="{INK}"/>')
    parts.append('<text x="36" y="306" font-size="11.5" font-weight="700" fill="#ffffff">The 3-2-1 Rule + Monthly Automated Restore Drill</text>')

    boxes = [
        (36, 152, "3 Copies", "Primary + 2 backups"),
        (202, 166, "2 Storage Types", "Local disk + object store"),
        (382, 166, "1 Off-Site / Immutable", "Survives fire &amp; ransomware"),
        (562, 164, "Tested Restore!", "Restore to scratch DB monthly"),
    ]
    for bx, bw, btitle, bsub in boxes:
        is_last = btitle.startswith("Tested")
        fill = GREEN if is_last else "#1e293b"
        parts.append(f'<rect x="{bx}" y="316" width="{bw}" height="40" rx="5" fill="{fill}" stroke="#475569" stroke-width="0.8"/>')
        parts.append(f'<text x="{bx + bw/2}" y="333" text-anchor="middle" font-size="10.5" font-weight="700" fill="#ffffff">{btitle}</text>')
        parts.append(f'<text x="{bx + bw/2}" y="348" text-anchor="middle" font-size="10" fill="#e2e8f0">{bsub}</text>')

    return svg_wrap(w, h, "\n  ".join(parts))


def main() -> None:
    generators = {
        "fig01_spreadsheet_vs_db.svg": fig01_spreadsheet_vs_db,
        "fig02_normalization_1nf_3nf.svg": fig02_normalization_1nf_3nf,
        "fig03_sql_joins_visual.svg": fig03_sql_joins_visual,
        "fig04_btree_index_lookup.svg": fig04_btree_index_lookup,
        "fig05_acid_transaction_timeline.svg": fig05_acid_transaction_timeline,
        "fig06_query_execution_order.svg": fig06_query_execution_order,
        "fig07_backup_pitr_architecture.svg": fig07_backup_pitr_architecture,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    for fname, fn in generators.items():
        path = OUT / fname
        path.write_text(fn(), encoding="utf-8")
        print(f"Wrote {path} ({path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
