"""Sales analysis: KPIs and grouped aggregations.

Every function takes a *cleaned* DataFrame (see ``data_cleaning.clean_data``)
and returns a plain ``dict`` or ``DataFrame`` — no plotting, no I/O — so the
logic can be tested in isolation and reused by the notebook, CLI, or report.
"""

from __future__ import annotations

import pandas as pd

WEEKDAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def calculate_kpis(df: pd.DataFrame) -> dict:
    """Headline KPIs for the whole dataset."""
    total_revenue = float(df["total_sales"].sum())
    total_transactions = int(df["transaction_id"].nunique())
    total_quantity = int(df["transaction_qty"].sum())
    return {
        "total_revenue": round(total_revenue, 2),
        "total_transactions": total_transactions,
        "total_quantity": total_quantity,
        "average_transaction_value": round(
            total_revenue / total_transactions, 2
        ) if total_transactions else 0.0,
        "average_items_per_transaction": round(
            total_quantity / total_transactions, 2
        ) if total_transactions else 0.0,
        "average_unit_price": round(float(df["unit_price"].mean()), 2) if len(df) else 0.0,
    }


def monthly_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue and transaction count per calendar month (chronological)."""
    grouped = (
        df.groupby(["month", "month_name"], as_index=False)
        .agg(
            revenue=("total_sales", "sum"),
            transactions=("transaction_id", "nunique"),
            quantity=("transaction_qty", "sum"),
        )
        .sort_values("month")
    )
    grouped["revenue"] = grouped["revenue"].round(2)
    grouped["mom_growth_pct"] = (
        grouped["revenue"].pct_change().mul(100).round(2)
    )
    return grouped


def sales_by_store(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue per store location, sorted descending."""
    grouped = (
        df.groupby("store_location", as_index=False)
        .agg(
            revenue=("total_sales", "sum"),
            transactions=("transaction_id", "nunique"),
            quantity=("transaction_qty", "sum"),
        )
        .sort_values("revenue", ascending=False)
    )
    grouped["revenue"] = grouped["revenue"].round(2)
    grouped["revenue_share_pct"] = (
        grouped["revenue"] / grouped["revenue"].sum() * 100
    ).round(2)
    return grouped


def sales_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue per product category, sorted descending."""
    grouped = (
        df.groupby("product_category", as_index=False)
        .agg(
            revenue=("total_sales", "sum"),
            transactions=("transaction_id", "nunique"),
            quantity=("transaction_qty", "sum"),
        )
        .sort_values("revenue", ascending=False)
    )
    grouped["revenue"] = grouped["revenue"].round(2)
    grouped["revenue_share_pct"] = (
        grouped["revenue"] / grouped["revenue"].sum() * 100
    ).round(2)
    return grouped


def sales_by_product_type(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Revenue per product type, sorted descending (top ``top_n``)."""
    grouped = (
        df.groupby("product_type", as_index=False)
        .agg(
            revenue=("total_sales", "sum"),
            quantity=("transaction_qty", "sum"),
        )
        .sort_values("revenue", ascending=False)
        .head(top_n)
    )
    grouped["revenue"] = grouped["revenue"].round(2)
    return grouped


def sales_by_hour(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue per hour of day (0–23, chronological)."""
    grouped = (
        df.groupby("hour", as_index=False)
        .agg(revenue=("total_sales", "sum"), transactions=("transaction_id", "nunique"))
        .sort_values("hour")
    )
    grouped["revenue"] = grouped["revenue"].round(2)
    return grouped


def sales_by_weekday(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue per weekday (Monday → Sunday)."""
    grouped = (
        df.groupby("weekday", as_index=False)
        .agg(revenue=("total_sales", "sum"), transactions=("transaction_id", "nunique"))
    )
    grouped["weekday"] = pd.Categorical(
        grouped["weekday"], categories=WEEKDAY_ORDER, ordered=True
    )
    grouped = grouped.sort_values("weekday")
    grouped["revenue"] = grouped["revenue"].round(2)
    return grouped.reset_index(drop=True)


def sales_by_store_and_category(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue pivot: rows = store, columns = category (for heatmaps/tables)."""
    pivot = df.pivot_table(
        index="store_location",
        columns="product_category",
        values="total_sales",
        aggfunc="sum",
        fill_value=0,
    ).round(2)
    return pivot
