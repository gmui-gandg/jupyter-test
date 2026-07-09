import subprocess
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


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
    today = date.today().isoformat()
    output_dir = PROJECT_ROOT / "docs" / "daily-status"
    output_dir.mkdir(parents=True, exist_ok=True)

    recent_commits = run_git(["log", "--since=24 hours ago", "--oneline", "--decorate"])
    changed_files = run_git(["status", "--short"])

    status = [
        f"# Daily Status - {today}",
        "",
        "## Recent Commits",
        "",
        recent_commits or "No commits in the last 24 hours.",
        "",
        "## Working Tree",
        "",
        changed_files or "No uncommitted changes.",
        "",
        "## Analysis Notes",
        "",
        "- Add findings, blockers, and next actions here.",
    ]

    path = output_dir / f"{today}.md"
    path.write_text("\n".join(status) + "\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
