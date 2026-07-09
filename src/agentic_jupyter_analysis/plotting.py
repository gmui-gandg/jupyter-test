from pathlib import Path


def plot_revenue_by_segment(summary_rows: list[dict[str, object]], output_path: str | Path) -> Path:
    """Create a simple bar chart for revenue by segment."""
    import matplotlib.pyplot as plt

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    labels = [str(row["segment"]) for row in summary_rows]
    values = [float(row["revenue"]) for row in summary_rows]

    figure, axis = plt.subplots(figsize=(8, 4.5))
    axis.bar(labels, values, color="#2f6f73")
    axis.set_title("Revenue by Segment")
    axis.set_xlabel("Segment")
    axis.set_ylabel("Revenue")
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(path, dpi=160)
    plt.close(figure)

    return path

