from agentic_jupyter_analysis.analysis import summarize_revenue_by_segment, top_segment


def test_summarize_revenue_by_segment_sorts_by_revenue() -> None:
    rows = [
        {"segment": "SMB", "units": 2, "revenue": 40.0},
        {"segment": "Enterprise", "units": 3, "revenue": 90.0},
        {"segment": "SMB", "units": 1, "revenue": 25.0},
    ]

    summary = summarize_revenue_by_segment(rows)

    assert summary == [
        {"segment": "Enterprise", "units": 3, "revenue": 90.0, "revenue_per_unit": 30.0},
        {"segment": "SMB", "units": 3, "revenue": 65.0, "revenue_per_unit": 21.67},
    ]


def test_top_segment_returns_none_for_empty_summary() -> None:
    assert top_segment([]) is None

