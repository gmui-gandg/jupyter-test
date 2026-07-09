import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from agentic_jupyter_analysis.analysis import summarize_revenue_by_segment  # noqa: E402
from agentic_jupyter_analysis.cleaning import clean_sales_rows  # noqa: E402
from agentic_jupyter_analysis.config import (  # noqa: E402
    FIGURES_DIR,
    PROCESSED_DATA_DIR,
    RAW_DATA_DIR,
    TABLES_DIR,
    WRITEUPS_DIR,
)
from agentic_jupyter_analysis.data_loading import read_csv_rows, write_csv_rows  # noqa: E402
from agentic_jupyter_analysis.plotting import plot_revenue_by_segment  # noqa: E402
from agentic_jupyter_analysis.report import write_markdown_report  # noqa: E402


def main() -> None:
    raw_rows = read_csv_rows(RAW_DATA_DIR / "sample_sales.csv")
    cleaned_rows = clean_sales_rows(raw_rows)
    summary_rows = summarize_revenue_by_segment(cleaned_rows)

    write_csv_rows(PROCESSED_DATA_DIR / "clean_sales.csv", cleaned_rows)
    write_csv_rows(TABLES_DIR / "revenue_by_segment.csv", summary_rows)
    plot_revenue_by_segment(summary_rows, FIGURES_DIR / "revenue_by_segment.png")
    write_markdown_report(WRITEUPS_DIR / "starter_analysis.md", summary_rows)

    print("Analysis complete.")
    print(f"Clean rows: {len(cleaned_rows)}")
    print(f"Summary rows: {len(summary_rows)}")


if __name__ == "__main__":
    main()
