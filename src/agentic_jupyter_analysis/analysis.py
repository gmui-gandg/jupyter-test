from collections import defaultdict
from collections.abc import Iterable


def summarize_revenue_by_segment(rows: Iterable[dict[str, object]]) -> list[dict[str, object]]:
    """Summarize revenue, units, and average revenue per unit by segment."""
    totals: dict[str, dict[str, float]] = defaultdict(lambda: {"units": 0.0, "revenue": 0.0})

    for row in rows:
        segment = str(row["segment"])
        totals[segment]["units"] += float(row["units"])
        totals[segment]["revenue"] += float(row["revenue"])

    summary = []
    for segment, values in totals.items():
        units = values["units"]
        revenue = values["revenue"]
        summary.append(
            {
                "segment": segment,
                "units": int(units),
                "revenue": round(revenue, 2),
                "revenue_per_unit": round(revenue / units, 2) if units else 0.0,
            }
        )

    return sorted(summary, key=lambda row: row["revenue"], reverse=True)


def top_segment(summary_rows: Iterable[dict[str, object]]) -> dict[str, object] | None:
    """Return the highest revenue segment from a summary table."""
    rows = list(summary_rows)
    if not rows:
        return None
    return max(rows, key=lambda row: float(row["revenue"]))

