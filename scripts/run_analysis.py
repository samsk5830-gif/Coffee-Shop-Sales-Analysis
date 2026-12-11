#!/usr/bin/env python3
"""Run the full Coffee Shop Sales Analysis pipeline.

Pipeline: load → clean → analyse → chart → report.

Examples
--------
    # Use the bundled sample data (generates it first if missing)
    python scripts/run_analysis.py

    # Use your own cleaned Excel/CSV file
    python scripts/run_analysis.py --data path/to/cleaned_data.xlsx

    # Regenerate sample data and write outputs elsewhere
    python scripts/run_analysis.py --generate-sample --output-dir outputs
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Allow running as `python scripts/run_analysis.py` from the repo root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import analysis
from src.config import FIGURES_DIR, OUTPUT_DIR, REPORTS_DIR, SAMPLE_DATA_PATH
from src.data_cleaning import clean_data, data_quality_report
from src.data_loader import load_data
from src.insights import generate_insights
from src.report import export_tables, generate_markdown_report
from src.visualization import plot_all_charts


def run_pipeline(data_path: Path, output_dir: Path) -> dict:
    figures_dir = output_dir / "figures"
    reports_dir = output_dir / "reports"

    raw = load_data(data_path)
    df = clean_data(raw)
    quality = data_quality_report(df)

    kpis = analysis.calculate_kpis(df)
    tables = {
        "monthly": analysis.monthly_sales(df),
        "store": analysis.sales_by_store(df),
        "category": analysis.sales_by_category(df),
        "product_type": analysis.sales_by_product_type(df),
        "hourly": analysis.sales_by_hour(df),
        "weekday": analysis.sales_by_weekday(df),
        "store_x_category": analysis.sales_by_store_and_category(df),
    }
    insights = generate_insights(
        kpis, tables["monthly"], tables["store"], tables["category"],
        tables["hourly"], tables["weekday"],
    )

    charts = plot_all_charts(tables, figures_dir)
    csv_tables = export_tables(
        {k: v for k, v in tables.items() if k != "store_x_category"},
        reports_dir,
    )
    report_path = generate_markdown_report(kpis, tables, insights, quality, reports_dir / "report.md")

    print("\n=== KPIs ===")
    for key, value in kpis.items():
        print(f"  {key}: {value}")
    print("\n=== Insights ===")
    for text in insights:
        print(f"  - {text}")
    print(f"\nCharts written to : {figures_dir} ({len(charts)} files)")
    print(f"Tables written to : {reports_dir} ({len(csv_tables)} files)")
    print(f"Report written to : {report_path}")
    return {"kpis": kpis, "tables": tables, "insights": insights, "quality": quality}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data", type=Path, default=SAMPLE_DATA_PATH,
        help="Path to a CSV/Excel file (default: bundled sample data).",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=OUTPUT_DIR,
        help="Where charts and reports are written (default: outputs/).",
    )
    parser.add_argument(
        "--generate-sample", action="store_true",
        help="Regenerate the sample dataset before running.",
    )
    args = parser.parse_args()

    if args.generate_sample or not args.data.exists():
        from scripts.generate_sample_data import generate

        args.data.parent.mkdir(parents=True, exist_ok=True)
        generate().to_csv(args.data, index=False)
        print(f"Generated sample data at {args.data}")

    run_pipeline(args.data, args.output_dir)


if __name__ == "__main__":
    main()
