from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "docs" / "agent-drafts"


def read_if_exists(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return f"{path} does not exist yet."


def list_paths(path: Path) -> str:
    if not path.exists():
        return f"{path} does not exist yet."
    files = sorted(item for item in path.iterdir() if item.is_file() and item.name != ".gitkeep")
    if not files:
        return "No generated files yet."
    return "\n".join(f"- {item.relative_to(PROJECT_ROOT)}" for item in files)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    output_path = OUTPUT_DIR / f"analysis-writeup-{timestamp}.md"

    content = [
        "# Analysis Writer Context",
        "",
        "Use `agents/analysis-writer.md` to draft or improve an analysis writeup.",
        "",
        "## Project Notes",
        "",
        read_if_exists(PROJECT_ROOT / "docs" / "project-notes.md"),
        "",
        "## Available Tables",
        "",
        list_paths(PROJECT_ROOT / "reports" / "tables"),
        "",
        "## Available Figures",
        "",
        list_paths(PROJECT_ROOT / "reports" / "figures"),
        "",
        "## Existing Writeups",
        "",
        list_paths(PROJECT_ROOT / "reports" / "writeups"),
    ]

    output_path.write_text("\n".join(content) + "\n", encoding="utf-8")
    print(output_path)


if __name__ == "__main__":
    main()
