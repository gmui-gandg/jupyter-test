# Developer Workflow

This project is designed for data analysis work in VS Code, Jupyter notebooks, Python modules, and local AI-assisted development. GitHub is used for history, collaboration, issues, and pull requests. Agent workflows start locally so they are easy to inspect, adjust, and trust before any server-side automation is added.

## Core Idea

Use each surface for the kind of work it is best at:

- Jupyter notebooks are for exploration, narrative, charts, and early analysis thinking.
- Python modules in `src/` are for reusable, testable logic.
- Scripts in `scripts/` are for repeatable project actions.
- Markdown files in `agents/` describe how AI assistants should help with specific tasks.
- Markdown files in `docs/` preserve project context, decisions, and daily status.
- GitHub stores the shared history and provides issues, pull requests, and review context.

## Daily Workstream

Start from VS Code:

```powershell
code .
```

Create or switch to a working branch:

```powershell
git checkout -b analysis/descriptive-sales-summary
```

Open a notebook for exploration:

```text
notebooks/00_exploration.ipynb
notebooks/01_analysis.ipynb
notebooks/02_writeup.ipynb
```

As notebook code becomes useful beyond one cell, move it into `src/agentic_jupyter_analysis/`. The notebook should then import the function instead of owning the only copy of the logic.

Run the repeatable analysis flow:

```powershell
python scripts/run_analysis.py
```

Run tests before committing:

```powershell
python -m pytest
```

Generate a local status note when useful:

```powershell
python scripts/generate_status.py
```

Review changes and commit:

```powershell
git status
git diff
git add .
git commit -m "Summarize sales revenue by segment"
```

## How To Use Agents

Agents are role descriptions that help ChatGPT, Codex, or another assistant behave consistently. They are not separate services in the first version of this project. You invoke them by giving the assistant the relevant file plus the context it needs.

Use the agent specs this way:

- `agents/code-review.md`: ask for a review before committing or opening a pull request.
- `agents/commit-helper.md`: ask for a concise commit summary and message.
- `agents/analysis-writer.md`: ask for a draft writeup from notebook outputs, tables, and charts.
- `agents/daily-status.md`: ask for a daily progress summary from recent changes and notes.

Example request:

```text
Use agents/code-review.md. Review my current diff for correctness, reproducibility, and missing tests.
```

Another example:

```text
Use agents/analysis-writer.md. Draft a short analysis writeup from reports/tables and reports/figures.
```

## What To Put Where

Keep notebook cells focused on:

- loading a small amount of context
- calling reusable functions
- visual inspection
- explaining assumptions and findings

Move code into `src/` when it:

- will be reused by more than one notebook or script
- contains data cleaning rules
- calculates metrics
- creates charts used in reports
- should have unit tests

Use `scripts/` when a task should be repeatable from the command line, such as regenerating outputs or creating a status note.

Use `docs/` for durable human-readable context, such as project notes, decisions, and daily status.

## Suggested End-Of-Day Checklist

Before stopping for the day:

- Save notebooks with clear narrative notes.
- Move stable logic from notebooks into `src/`.
- Run the analysis script if outputs changed.
- Run tests if code changed.
- Generate or write a short status note.
- Commit small, coherent changes.

## Working With GitHub

GitHub is useful even before adding GitHub Actions:

- Push branches for backup and collaboration.
- Use issues to track analysis questions and follow-ups.
- Use pull requests when a change needs review.
- Use PR descriptions to capture the analysis goal, validation, data notes, and agent review notes.

The project can add GitHub Actions later. A good time to add them is after the local commands are stable and you know which checks are worth running automatically.

## Agent Guardrails

When using an assistant, keep the workflow evidence-based:

- Ask agents to cite files, commands, diffs, tables, or notebook outputs.
- Treat generated writeups as drafts until reviewed by a human.
- Do not let an agent invent results that are not present in the repo.
- Keep reusable business logic in Python modules, not only in chat history.
- Commit prompt files and agent specs when they become part of the project workflow.

