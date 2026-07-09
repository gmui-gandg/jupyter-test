from agentic_jupyter_analysis.cleaning import clean_sales_rows, coerce_float


def test_coerce_float_handles_blanks_and_numbers() -> None:
    assert coerce_float("10.5") == 10.5
    assert coerce_float("") is None
    assert coerce_float("not-a-number", default=0.0) == 0.0


def test_clean_sales_rows_drops_invalid_records() -> None:
    rows = [
        {
            "date": "2026-01-01",
            "segment": "Enterprise",
            "region": "East",
            "units": "4",
            "revenue": "80",
        },
        {"date": "2026-01-02", "segment": "SMB", "region": "West", "units": "", "revenue": "30"},
    ]

    assert clean_sales_rows(rows) == [
        {
            "date": "2026-01-01",
            "segment": "Enterprise",
            "region": "East",
            "units": 4,
            "revenue": 80.0,
        }
    ]
