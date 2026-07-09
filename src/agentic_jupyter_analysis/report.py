from datetime import UTC, datetime
from pathlib import Path

from agentic_jupyter_analysis.analysis import top_segment


def render_markdown_report(summary_rows: list[dict[str, object]]) -> str:
    """Render a concise analysis writeup from summary rows."""
    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    leader = top_segment(summary_rows)

    lines = [
        "# Starter Analysis Writeup",
        "",
        f"Generated: {generated_at}",
        "",
        "## Key Finding",
        "",
    ]

    if leader is None:
        lines.append("No valid rows were available for analysis.")
    else:
        lines.append(
            f"The highest revenue segment is **{leader['segment']}** with "
            f"${float(leader['revenue']):,.2f} in revenue."
        )

    lines.extend(
        [
            "",
            "## Segment Summary",
            "",
            "| Segment | Units | Revenue | Revenue per Unit |",
            "| --- | ---: | ---: | ---: |",
        ]
    )

    for row in summary_rows:
        lines.append(
            f"| {row['segment']} | {row['units']} | "
            f"${float(row['revenue']):,.2f} | ${float(row['revenue_per_unit']):,.2f} |"
        )

    lines.extend(
        [
            "",
            "## Agent Notes",
            "",
            "- Treat this report as a generated draft.",
            "- Review charts, assumptions, and business context before publishing.",
        ]
    )

    return "\n".join(lines) + "\n"


def write_markdown_report(path: str | Path, summary_rows: list[dict[str, object]]) -> Path:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_markdown_report(summary_rows), encoding="utf-8")
    return output_path

