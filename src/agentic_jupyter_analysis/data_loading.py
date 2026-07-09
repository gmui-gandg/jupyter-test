import csv
from collections.abc import Iterable
from pathlib import Path

Row = dict[str, str]


def read_csv_rows(path: str | Path) -> list[Row]:
    """Read a CSV file into a list of dictionaries."""
    with Path(path).open(newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def write_csv_rows(path: str | Path, rows: Iterable[dict[str, object]]) -> None:
    """Write dictionaries to CSV, creating the parent directory if needed."""
    rows = list(rows)
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        output_path.write_text("", encoding="utf-8")
        return

    fieldnames = list(rows[0].keys())
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
