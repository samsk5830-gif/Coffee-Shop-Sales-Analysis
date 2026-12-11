"""Tests for src.data_cleaning."""

from src.data_cleaning import clean_data, data_quality_report


def test_drops_duplicate_transaction_ids(raw_df):
    df = clean_data(raw_df)
    assert df["transaction_id"].is_unique


def test_drops_rows_with_invalid_time(raw_df):
    df = clean_data(raw_df)
    # Row with "bad-time" must be gone; duplicate id 3 collapses to one row.
    assert len(df) == 3


def test_adds_derived_columns(clean_df):
    for col in ["month", "month_name", "weekday", "hour"]:
        assert col in clean_df.columns
    jan = clean_df[clean_df["month"] == 1]
    assert (jan["month_name"] == "January").all()
    assert (jan["hour"] == [8, 9]).all()


def test_does_not_mutate_input(raw_df):
    original_columns = list(raw_df.columns)
    clean_data(raw_df)
    assert list(raw_df.columns) == original_columns


def test_quality_report(clean_df):
    report = data_quality_report(clean_df)
    assert report["rows"] == 3
    assert report["missing_values"] == 0
    assert report["duplicate_transaction_ids"] == 0
    assert report["date_min"] == "2023-01-15"
    assert report["date_max"] == "2023-02-10"
