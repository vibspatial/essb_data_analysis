# essb_data_analysis

Vocabulary and task list for spatial omics data analysis.

## Set up the Python environment

The environment is managed with [uv](https://docs.astral.sh/uv/). Dependencies
are declared in `pyproject.toml` and pinned in `uv.lock`.

1. Install uv, if you don't have it yet:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. From the repository root, create `.venv` and install the locked dependencies,
   including the dev tools (`pytest`, `ruff`):

   ```bash
   uv sync
   ```

   uv downloads a matching Python (3.12 or newer) if none is installed.

3. Run Python and the tools from the environment:

   ```bash
   .venv/bin/python
   .venv/bin/pytest
   .venv/bin/ruff check .
   ```

## Change dependencies

Add or remove a dependency with uv, which updates `pyproject.toml` and `uv.lock`
together:

```bash
uv add <package>
uv add --dev <package>
uv remove <package>
```

Commit both files. To update the pinned versions within the declared ranges:

```bash
uv lock --upgrade
uv sync
```
