"""Tests for src.data_loader."""

import pytest

from src.data_loader import SchemaError, load_data, validate_schema


def test_validate_schema_accepts_required_columns(raw_df):
    validate_schema(raw_df)  # must not raise


def test_validate_schema_rejects_missing_columns(raw_df):
    with pytest.raises(SchemaError, match="unit_price"):
        validate_schema(raw_df.drop(columns=["unit_price"]))


def test_load_data_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_data(tmp_path / "nope.csv")


def test_load_data_csv_roundtrip(tmp_path, raw_df):
    path = tmp_path / "data.csv"
    raw_df.to_csv(path, index=False)
    loaded = load_data(path)
    assert list(loaded.columns) == list(raw_df.columns)
    assert len(loaded) == len(raw_df)


def test_load_data_rejects_unknown_extension(tmp_path):
    path = tmp_path / "data.txt"
    path.write_text("hello")
    with pytest.raises(ValueError, match="Unsupported file type"):
        load_data(path)
