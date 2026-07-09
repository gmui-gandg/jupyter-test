# Agentic Jupyter Data Analysis Project

This repository is a lightweight scaffold for managing a reproducible data analysis project with Jupyter notebooks, Python modules, tests, and AI-agent workflow documents.

## Goals

- Keep exploratory analysis in notebooks.
- Keep reusable logic in `src/agentic_jupyter_analysis/`.
- Make results reproducible from scripts.
- Use GitHub pull requests and local agent prompts to support daily work.

## Project Layout

```text
data/                 Input, intermediate, and processed datasets
notebooks/            Exploration, analysis, and writeup notebooks
src/                  Reusable Python package
tests/                Unit tests for reusable logic
reports/              Generated figures, tables, and writeups
scripts/              Repeatable project commands
agents/               Agent role specs for daily workflows
prompts/              Reusable prompt templates
docs/                 Project memory, decisions, and status notes
.github/              PR template and issue templates
```

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python scripts/run_analysis.py
python -m pytest
```

Open the notebooks after installing the project:

```powershell
jupyter lab
```

## Daily Workflow

1. Create a feature branch for each analysis or code change.
2. Use notebooks for exploration and narrative context.
3. Move reusable logic into `src/agentic_jupyter_analysis/`.
4. Run `python scripts/run_analysis.py` to regenerate core outputs.
5. Run `python -m pytest` before opening a pull request.
6. Use the agent specs in `agents/` to draft reviews, writeups, commit summaries, and daily status.

See `docs/developer-workflow.md` for a fuller guide to the VS Code, Jupyter, GitHub, and local-agent workflow.

Useful local agent-context commands:

```powershell
python scripts/draft_commit_summary.py
python scripts/draft_review.py
python scripts/draft_writeup.py
python scripts/generate_status.py
```

## Agent Workflow Model

The first version of this project keeps agents local-first and document-driven. Each agent role has:

- a clear goal
- expected inputs
- expected outputs
- rules and guardrails

This makes the workflow usable in Codex, ChatGPT, GitHub comments, or future automation without locking the project to one vendor. GitHub Actions are intentionally deferred until the local commands are stable and worth automating.
