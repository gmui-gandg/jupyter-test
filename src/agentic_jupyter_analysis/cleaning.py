from collections.abc import Iterable


def coerce_float(value: object, default: float | None = None) -> float | None:
    """Convert a value to float while tolerating blanks and malformed values."""
    if value is None:
        return default
    text = str(value).strip()
    if not text:
        return default
    try:
        return float(text)
    except ValueError:
        return default


def clean_sales_rows(rows: Iterable[dict[str, object]]) -> list[dict[str, object]]:
    """Normalize the starter sales dataset used by scripts and notebooks."""
    cleaned: list[dict[str, object]] = []
    for row in rows:
        revenue = coerce_float(row.get("revenue"))
        units = coerce_float(row.get("units"))
        if revenue is None or units is None:
            continue

        cleaned.append(
            {
                "date": str(row.get("date", "")).strip(),
                "segment": str(row.get("segment", "")).strip(),
                "region": str(row.get("region", "")).strip(),
                "units": int(units),
                "revenue": round(revenue, 2),
            }
        )
    return cleaned

