"""Convert each sheet of a spreadsheet to a Markdown table, one file per sheet.

Each spreadsheet row becomes one table line, without column padding, so a diff
shows exactly the rows that changed.

Usage (from the repository root):

    .venv/bin/python scripts/xlsx_to_markdown.py
    .venv/bin/python scripts/xlsx_to_markdown.py path/to/file.xlsx --out-dir path/to/dir
"""

import argparse
from pathlib import Path

import pandas as pd

DEFAULT_XLSX = Path("Draft for basic vocabulary and task list.xlsx")


def cell_to_markdown(value: str) -> str:
    """Escape a cell value so it stays inside one Markdown table cell."""
    value = value.strip().replace("\r\n", "\n")
    return value.replace("|", r"\|").replace("\n", "<br>")


def sheet_to_markdown(title: str, sheet: pd.DataFrame) -> str:
    """Render a sheet as a Markdown document with a title and one table."""
    lines = [f"# {title}", ""]
    lines.append("| " + " | ".join(cell_to_markdown(c) for c in sheet.columns) + " |")
    lines.append("|" + "|".join("---" for _ in sheet.columns) + "|")
    for row in sheet.itertuples(index=False):
        lines.append("| " + " | ".join(cell_to_markdown(v) for v in row) + " |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("xlsx", nargs="?", type=Path, default=DEFAULT_XLSX)
    parser.add_argument("--out-dir", type=Path, default=Path("."))
    args = parser.parse_args()

    sheets = pd.read_excel(args.xlsx, sheet_name=None, dtype=str, keep_default_na=False)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, sheet in sheets.items():
        out = args.out_dir / f"{name.strip().lower().replace(' ', '_')}.md"
        out.write_text(
            sheet_to_markdown(name.strip().capitalize(), sheet), encoding="utf-8"
        )
        print(f"{out}: {len(sheet)} rows")


if __name__ == "__main__":
    main()
