## Repository

This repository holds a vocabulary and task list for spatial omics data
analysis, and Python code that works with them:

- `vocabulary.md`: terms, with their category, definition and linked terms.
- `tasks.md`: analysis tasks, with their input, output and related tasks.

Edit these Markdown files. Each table row is one line without column padding,
so a diff shows exactly the rows that changed; keep it that way.
`Draft for basic vocabulary and task list.xlsx` is the original draft they
started from: do not edit it or regenerate the Markdown files from it.

## Python environment

Canonical environment: `.venv`, managed with uv from `pyproject.toml` and
`uv.lock`. Setup steps are in `README.md`.

Use the environment as-is. Do not sync, update or install into it (no
`uv sync`, `uv run`, `uv add` or `pip install`) unless the user asks. When the
user asks for a new dependency, add it with `uv add <package>` (or
`uv add --dev <package>` for dev tools) so `pyproject.toml` and `uv.lock` stay
in step.

Run Python, tests and lint by calling the environment's binaries directly via
their `.venv/bin/` path rather than sourcing `activate`:

```bash
.venv/bin/python path/to/script.py
.venv/bin/pytest
.venv/bin/ruff check path/to/changed_file.py
```

## Editing files

Edit files with the agent's file-editing tool (Claude Code: `Edit`; Codex:
`apply_patch`), not with `sed -i` or other in-place shell edits. Use
`sed -n` only to read.

## Test scope

Run only the focused tests directly affected by a change.

Do not run the full test suite by default. Run it only when:

- the user explicitly requests it; or
- the change is broad enough that focused tests cannot give reasonable coverage, in which case ask the user first.

Prefer focused commands such as:

```bash
.venv/bin/pytest -q path/to/test_module.py
.venv/bin/pytest -q path/to/test_module.py::test_specific_behavior
```

## Lint checks

Before finishing changes, lint and format the Python files you changed:

```bash
.venv/bin/ruff check <changed-file-paths>
.venv/bin/ruff format <changed-file-paths>
```

Review any automatic fixes and rerun until the checks pass. Report any
unresolved failures.

## Code explanation references

When explaining or reviewing repository code:

- Include clickable Markdown links with the exact current line number for the functions, branches, and call sites central to the explanation.
- For event flows, link each material step to its implementation rather than linking only the containing class or module.
- Re-check line numbers against the current working tree immediately before responding because edits may move them.
- Use paths relative to the repository root, with one starting line, not line ranges.
- Do not overload explanations with links to incidental symbols.

## Codex config

Repository-local Codex settings for this project live in `.codex/config.toml`.

When checking or updating Codex sandbox, cache, approval, or environment settings for this repo,
use `.codex/config.toml` first rather than `~/.codex/config.toml`.
