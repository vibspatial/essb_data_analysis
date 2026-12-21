# essb_data_analysis

Vocabulary and task list for spatial omics data analysis.

## Contents

- [Glossary](glossary.md): terms for spatial omics data analysis, grouped by
  category, with definitions and links to related terms.
- [Analysis pipeline](pipeline.md): a flowchart of the analysis stages, and the
  input, output and related tasks of each task.
- `Draft for basic vocabulary and task list.xlsx`: the original draft the two
  pages started from, kept for reference and no longer updated.

## Editing the pages

Edit `glossary.md` and `pipeline.md` directly: they are the only copy of the
content.

**Glossary.** Each category is a `##` section, listed under Contents at the
top. Each term is a `###` heading in the section of its main category,
followed by:

- its definition, as one paragraph;
- `*Also in: …*`, naming its other categories, if it has any;
- `**Related:**`, with links to related terms separated by ` · `.

**Pipeline.** Each stage is a `##` section, listed in order under Stages. Each
task is a `###` heading in its stage, followed by bullets for **Input**,
**Output** and **Related tasks**. The flowchart at the top lists the tasks of
each stage in its box, and its arrows give the order of the stages: when you
add, rename or move a task or stage, change the chart too.

**Links.** A link to a term or task points to the anchor GitHub makes from its
heading: lowercase, punctuation removed except hyphens, and spaces replaced by
hyphens. For example, `### imaging mass cytometry (IMC)` becomes
`#imaging-mass-cytometry-imc`, and `## Microscopy/Imaging` becomes
`#microscopyimaging`. Keep headings unique within a page. When you rename a
heading, its anchor changes: search the page for the old anchor and update
every link to it.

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
