import subprocess
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "docs" / "agent-drafts"


def run_git(args: list[str]) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=PROJECT_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip() or result.stderr.strip()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    output_path = OUTPUT_DIR / f"commit-summary-{timestamp}.md"

    content = [
        "# Commit Helper Context",
        "",
        "Use `agents/commit-helper.md` to turn this context into a commit message.",
        "",
        "## Git Status",
        "",
        "```text",
        run_git(["status", "--short"]) or "No changes detected.",
        "```",
        "",
        "## Unstaged Diff",
        "",
        "```diff",
        run_git(["diff"]) or "No unstaged diff.",
        "```",
        "",
        "## Staged Diff",
        "",
        "```diff",
        run_git(["diff", "--staged"]) or "No staged diff.",
        "```",
    ]

    output_path.write_text("\n".join(content) + "\n", encoding="utf-8")
    print(output_path)


if __name__ == "__main__":
    main()
