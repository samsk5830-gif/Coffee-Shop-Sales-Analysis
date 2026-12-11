"""Data loading and schema validation.

Replaces the original notebook's ``google.colab.files.upload()`` +
``pd.read_excel("cleaned_data.xlsx")`` flow with a reproducible, local
loader that accepts CSV or Excel files and fails loudly on bad input.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.config import REQUIRED_COLUMNS


class SchemaError(ValueError):
    """Raised when an input file does not match the expected schema."""


def validate_schema(df: pd.DataFrame) -> None:
    """Raise :class:`SchemaError` if required columns are missing."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise SchemaError(
            f"Input data is missing required column(s): {missing}. "
            f"Expected columns: {REQUIRED_COLUMNS}"
        )


def load_data(path: str | Path) -> pd.DataFrame:
    """Load a CSV or Excel file into a DataFrame and validate its schema.

    Parameters
    ----------
    path:
        Path to a ``.csv``, ``.xlsx`` or ``.xls`` file. For Excel files
        the ``Transactions`` sheet is used when present, otherwise the
        first sheet.

    Returns
    -------
    pandas.DataFrame
        Raw (uncleaned) data with the expected schema.

    Raises
    ------
    FileNotFoundError
        If ``path`` does not exist.
    SchemaError
        If required columns are missing.
    ValueError
        If the file extension is not supported.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Data file not found: {path}\n"
            "Tip: run `python scripts/generate_sample_data.py` to create "
            "sample data, or pass your own file with --data."
        )

    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix in {".xlsx", ".xls"}:
        sheets = pd.ExcelFile(path).sheet_names
        sheet = "Transactions" if "Transactions" in sheets else sheets[0]
        df = pd.read_excel(path, sheet_name=sheet)
    else:
        raise ValueError(
            f"Unsupported file type '{suffix}'. Use .csv, .xlsx or .xls."
        )

    validate_schema(df)
    return df
