"""Coffee Shop Sales Analysis — reusable analysis package."""

from src.analysis import calculate_kpis, monthly_sales, sales_by_category, sales_by_store
from src.data_cleaning import clean_data, data_quality_report
from src.data_loader import load_data

__all__ = [
    "calculate_kpis",
    "clean_data",
    "data_quality_report",
    "load_data",
    "monthly_sales",
    "sales_by_category",
    "sales_by_store",
]
__version__ = "1.0.0"
