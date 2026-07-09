import subprocess
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "docs" / "agent-drafts"


def run_command(args: list[str]) -> str:
    result = subprocess.run(
        args,
        cwd=PROJECT_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip() or result.stderr.strip()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    output_path = OUTPUT_DIR / f"code-review-{timestamp}.md"

    content = [
        "# Code Review Context",
        "",
        "Use `agents/code-review.md` and `prompts/review_prompt.md` to review this context.",
        "",
        "## Git Status",
        "",
        "```text",
        run_command(["git", "status", "--short"]) or "No changes detected.",
        "```",
        "",
        "## Diff",
        "",
        "```diff",
        run_command(["git", "diff"]) or "No unstaged diff.",
        "```",
        "",
        "## Tests",
        "",
        "```text",
        run_command(["python", "-m", "pytest"]),
        "```",
    ]

    output_path.write_text("\n".join(content) + "\n", encoding="utf-8")
    print(output_path)


if __name__ == "__main__":
    main()
