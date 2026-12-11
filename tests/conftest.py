"""Shared fixtures: a small, hand-computable cleaned dataset."""

from __future__ import annotations

import pandas as pd
import pytest

from src.data_cleaning import clean_data


@pytest.fixture
def raw_df() -> pd.DataFrame:
    return pd.DataFrame({
        "transaction_id": [1, 2, 3, 3, 4],  # id 3 duplicated on purpose
        "transaction_date": ["2023-01-15", "2023-01-15", "2023-02-10", "2023-02-10", "2023-02-10"],
        "transaction_time": ["08:30:00", "09:00:00", "10:00:00", "10:00:00", "bad-time"],
        "transaction_qty": [2, 1, 3, 3, 1],
        "store_id": [1, 1, 2, 2, 2],
        "store_location": ["Hell's Kitchen", "Hell's Kitchen", "Astoria", "Astoria", "Astoria"],
        "product_id": [10, 11, 12, 12, 13],
        "product_category": ["Coffee", "Bakery", "Coffee", "Coffee", "Bakery"],
        "product_type": ["Latte", "Croissant", "Latte", "Latte", "Muffin"],
        "unit_price": [3.50, 3.00, 3.50, 3.50, 2.75],
        "total_sales": [7.00, 3.00, 10.50, 10.50, 2.75],
    })


@pytest.fixture
def clean_df(raw_df: pd.DataFrame) -> pd.DataFrame:
    return clean_data(raw_df)
