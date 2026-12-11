"""Report export: CSV tables + a Markdown summary report."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def export_tables(tables: dict[str, pd.DataFrame], reports_dir: str | Path) -> list[Path]:
    """Write each analysis table to ``reports_dir/<name>.csv``."""
    reports_dir = Path(reports_dir)
    reports_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for name, table in tables.items():
        path = reports_dir / f"{name}.csv"
        table.to_csv(path, index=False)
        saved.append(path)
    return saved


def _md_table(df: pd.DataFrame, max_rows: int = 15) -> str:
    """Render a DataFrame as a GitHub-flavoured Markdown table (no tabulate dep)."""
    df = df.head(max_rows)
    headers = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for _, row in df.iterrows():
        lines.append("| " + " | ".join(str(v) for v in row) + " |")
    return "\n".join(lines)


def generate_markdown_report(kpis: dict, tables: dict, insights: list[str],
                             quality: dict, path: str | Path) -> Path:
    """Write a self-contained Markdown report to ``path``."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Coffee Shop Sales Analysis — Report",
        "",
        "## Key Performance Indicators",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total Revenue | ${kpis['total_revenue']:,.2f} |",
        f"| Total Transactions | {kpis['total_transactions']:,} |",
        f"| Total Items Sold | {kpis['total_quantity']:,} |",
        f"| Average Transaction Value | ${kpis['average_transaction_value']:,.2f} |",
        f"| Avg Items per Transaction | {kpis['average_items_per_transaction']:.2f} |",
        f"| Average Unit Price | ${kpis['average_unit_price']:,.2f} |",
        "",
        "## Key Insights",
        "",
    ]
    lines += [f"- {text}" for text in insights]
    lines += [
        "",
        "## Data Quality",
        "",
        f"- Rows analysed: {quality['rows']:,}",
        f"- Date range: {quality['date_min']} → {quality['date_max']}",
        f"- Missing values after cleaning: {quality['missing_values']}",
        f"- Duplicate transaction IDs after cleaning: {quality['duplicate_transaction_ids']}",
        "",
        "## Monthly Sales",
        "",
        _md_table(tables["monthly"]),
        "",
        "## Sales by Store Location",
        "",
        _md_table(tables["store"]),
        "",
        "## Sales by Product Category",
        "",
        _md_table(tables["category"]),
        "",
        "## Sales by Hour",
        "",
        _md_table(tables["hourly"]),
        "",
        "_Generated automatically by `scripts/run_analysis.py`._",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
