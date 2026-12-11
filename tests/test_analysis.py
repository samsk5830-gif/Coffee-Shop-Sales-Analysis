"""Tests for src.analysis and src.insights."""

from src import analysis
from src.insights import generate_insights


def test_kpis(clean_df):
    kpis = analysis.calculate_kpis(clean_df)
    assert kpis["total_revenue"] == 20.50
    assert kpis["total_transactions"] == 3
    assert kpis["total_quantity"] == 6
    assert kpis["average_transaction_value"] == round(20.50 / 3, 2)


def test_monthly_sales_is_chronological(clean_df):
    monthly = analysis.monthly_sales(clean_df)
    assert list(monthly["month"]) == [1, 2]
    assert list(monthly["revenue"]) == [10.00, 10.50]


def test_sales_by_store_sorted_descending(clean_df):
    store = analysis.sales_by_store(clean_df)
    assert store.iloc[0]["store_location"] == "Astoria"  # 10.50 > 10.00
    assert abs(store["revenue_share_pct"].sum() - 100.0) < 0.01


def test_sales_by_category(clean_df):
    category = analysis.sales_by_category(clean_df)
    assert category.iloc[0]["product_category"] == "Coffee"
    assert category.iloc[-1]["product_category"] == "Bakery"


def test_sales_by_hour_and_weekday(clean_df):
    hourly = analysis.sales_by_hour(clean_df)
    assert list(hourly["hour"]) == [8, 9, 10]
    weekday = analysis.sales_by_weekday(clean_df)
    assert weekday["weekday"].tolist() == ["Friday", "Sunday"]  # Mon-first order


def test_insights_mention_top_store_and_category(clean_df):
    kpis = analysis.calculate_kpis(clean_df)
    insights = generate_insights(
        kpis,
        analysis.monthly_sales(clean_df),
        analysis.sales_by_store(clean_df),
        analysis.sales_by_category(clean_df),
        analysis.sales_by_hour(clean_df),
        analysis.sales_by_weekday(clean_df),
    )
    joined = " ".join(insights)
    assert "Astoria" in joined
    assert "Coffee" in joined
    assert "Peak trading hour" in joined
