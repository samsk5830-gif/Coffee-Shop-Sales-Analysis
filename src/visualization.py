"""Charts. Each function renders one figure and saves it to disk.

Uses only matplotlib (no seaborn dependency) with a consistent coffee-themed
style from ``src.config.PLOT_STYLE``. Functions never ``show()`` — they save,
so the pipeline runs headless in CI / on a server.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless backend — safe on servers / CI
import matplotlib.pyplot as plt
import pandas as pd

from src.config import PLOT_STYLE


def _save(fig, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=PLOT_STYLE["dpi"], bbox_inches="tight")
    plt.close(fig)
    return path


def _bar(df: pd.DataFrame, x: str, y: str, title: str, xlabel: str, ylabel: str, path):
    fig, ax = plt.subplots(figsize=PLOT_STYLE["figure_size"])
    ax.bar(df[x].astype(str), df[y], color=PLOT_STYLE["color"])
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=PLOT_STYLE["grid_alpha"])
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    return _save(fig, path)


def plot_monthly_sales(monthly: pd.DataFrame, path) -> Path:
    return _bar(
        monthly, "month_name", "revenue",
        "Monthly Coffee Shop Revenue", "Month", "Revenue ($)", path,
    )


def plot_store_sales(store: pd.DataFrame, path) -> Path:
    return _bar(
        store, "store_location", "revenue",
        "Revenue by Store Location", "Store Location", "Revenue ($)", path,
    )


def plot_category_sales(category: pd.DataFrame, path) -> Path:
    return _bar(
        category, "product_category", "revenue",
        "Revenue by Product Category", "Category", "Revenue ($)", path,
    )


def plot_product_type_sales(product_type: pd.DataFrame, path) -> Path:
    return _bar(
        product_type, "product_type", "revenue",
        "Revenue by Product Type (Top 10)", "Product Type", "Revenue ($)", path,
    )


def plot_hourly_sales(hourly: pd.DataFrame, path) -> Path:
    fig, ax = plt.subplots(figsize=PLOT_STYLE["figure_size"])
    ax.plot(hourly["hour"], hourly["revenue"], marker="o", color=PLOT_STYLE["color"])
    ax.fill_between(hourly["hour"], hourly["revenue"], alpha=0.2, color=PLOT_STYLE["accent_color"])
    ax.set_title("Revenue by Hour of Day")
    ax.set_xlabel("Hour")
    ax.set_ylabel("Revenue ($)")
    ax.set_xticks(range(0, 24))
    ax.grid(alpha=PLOT_STYLE["grid_alpha"])
    return _save(fig, path)


def plot_weekday_sales(weekday: pd.DataFrame, path) -> Path:
    return _bar(
        weekday, "weekday", "revenue",
        "Revenue by Day of Week", "Weekday", "Revenue ($)", path,
    )


def plot_all_charts(tables: dict, figures_dir: str | Path) -> list[Path]:
    """Render every standard chart from the analysis tables dict."""
    figures_dir = Path(figures_dir)
    return [
        plot_monthly_sales(tables["monthly"], figures_dir / "monthly_sales.png"),
        plot_store_sales(tables["store"], figures_dir / "sales_by_store.png"),
        plot_category_sales(tables["category"], figures_dir / "sales_by_category.png"),
        plot_product_type_sales(tables["product_type"], figures_dir / "sales_by_product_type.png"),
        plot_hourly_sales(tables["hourly"], figures_dir / "sales_by_hour.png"),
        plot_weekday_sales(tables["weekday"], figures_dir / "sales_by_weekday.png"),
    ]
