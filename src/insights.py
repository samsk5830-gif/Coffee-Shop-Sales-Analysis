"""Automatic insight generation.

Turns the analysis tables into plain-English findings so the report and
README never have to be hand-updated. All statements are computed from the
data — nothing is hard-coded.
"""

from __future__ import annotations

import pandas as pd


def _money(value: float) -> str:
    return f"${value:,.2f}"


def generate_insights(kpis: dict, monthly: pd.DataFrame, store: pd.DataFrame,
                      category: pd.DataFrame, hourly: pd.DataFrame,
                      weekday: pd.DataFrame) -> list[str]:
    """Return a list of insight strings derived from the analysis tables."""
    insights: list[str] = []

    if len(monthly):
        best = monthly.loc[monthly["revenue"].idxmax()]
        worst = monthly.loc[monthly["revenue"].idxmin()]
        insights.append(
            f"{best['month_name']} recorded the highest monthly sales "
            f"({_money(best['revenue'])}), while {worst['month_name']} "
            f"recorded the lowest ({_money(worst['revenue'])})."
        )

    if len(store):
        top = store.iloc[0]
        insights.append(
            f"{top['store_location']} was the top-performing store location "
            f"with {_money(top['revenue'])} ({top['revenue_share_pct']:.1f}% of revenue)."
        )

    if len(category):
        top = category.iloc[0]
        bottom = category.iloc[-1]
        insights.append(
            f"{top['product_category']} was the highest-selling product category "
            f"({_money(top['revenue'])}), while {bottom['product_category']} "
            f"was the lowest ({_money(bottom['revenue'])})."
        )

    if len(hourly):
        peak = hourly.loc[hourly["revenue"].idxmax()]
        insights.append(
            f"Peak trading hour was {int(peak['hour']):02d}:00 with "
            f"{_money(peak['revenue'])} in revenue."
        )

    if len(weekday):
        best_day = weekday.loc[weekday["revenue"].idxmax()]
        insights.append(
            f"{best_day['weekday']} was the strongest day of the week "
            f"({_money(best_day['revenue'])})."
        )

    insights.append(
        f"Across {kpis['total_transactions']:,} transactions, the average "
        f"transaction value was {_money(kpis['average_transaction_value'])} "
        f"({kpis['average_items_per_transaction']:.2f} items per transaction)."
    )
    return insights
