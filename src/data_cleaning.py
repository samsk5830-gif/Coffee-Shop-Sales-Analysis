"""Data cleaning and feature engineering.

Pure functions (no I/O) so they are trivial to unit-test. ``clean_data``
is the single entry point used by the pipeline.
"""

from __future__ import annotations

import pandas as pd

from src.config import NUMERIC_COLUMNS


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw transaction data and add analysis-ready features.

    Steps
    -----
    1. Drop exact duplicate rows and duplicate ``transaction_id`` values
       (keeping the first occurrence).
    2. Coerce numeric columns to numbers, dropping rows that cannot be
       parsed.
    3. Parse ``transaction_date`` / ``transaction_time`` and drop rows
       with invalid dates.
    4. Drop rows with missing values in required fields.
    5. Add derived columns: ``month``, ``month_name``, ``weekday``,
       ``hour``.

    The input frame is never mutated.
    """
    df = df.copy()

    # 1. Duplicates -------------------------------------------------------
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["transaction_id"], keep="first")

    # 2. Numeric coercion -------------------------------------------------
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=NUMERIC_COLUMNS)

    # 3. Dates / times ----------------------------------------------------
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["transaction_time"] = pd.to_datetime(
        df["transaction_time"], format="%H:%M:%S", errors="coerce"
    )
    df = df.dropna(subset=["transaction_date", "transaction_time"])

    # 4. Remaining missing values ----------------------------------------
    df = df.dropna(subset=["store_location", "product_category", "product_type"])

    # 5. Derived features -------------------------------------------------
    df["month"] = df["transaction_date"].dt.month
    df["month_name"] = df["transaction_date"].dt.month_name()
    df["weekday"] = df["transaction_date"].dt.day_name()
    df["hour"] = df["transaction_time"].dt.hour

    return df.reset_index(drop=True)


def data_quality_report(df: pd.DataFrame) -> dict:
    """Return a small dict summarising data quality (used in reports/tests)."""
    return {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "duplicate_transaction_ids": int(df["transaction_id"].duplicated().sum()),
        "date_min": str(df["transaction_date"].min().date()) if len(df) else None,
        "date_max": str(df["transaction_date"].max().date()) if len(df) else None,
    }
