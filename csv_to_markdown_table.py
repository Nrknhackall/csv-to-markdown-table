"""Render CSV records as a Markdown pipe table."""
from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import TextIO


def _cell(value: str) -> str:
    return (value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace("\\", "\\\\").replace("|", "\\|").replace("\r\n", "<br>").replace("\n", "<br>").replace("\r", "<br>").replace("\t", " "))


def render(source: TextIO, right_align_numeric: bool = False) -> str:
    reader = csv.reader(source, strict=True)
    rows = list(reader)
    if not rows:
        raise ValueError("CSV file is empty")
    headers = rows[0]
    if not headers or any(not header for header in headers):
        raise ValueError("CSV header cells must not be empty")
    width = len(headers)
    normalized = [headers]
    for number, row in enumerate(rows[1:], 2):
        if len(row) > width:
            raise ValueError(f"row {number} has {len(row)} cells; header has {width}")
        normalized.append(row + [""] * (width - len(row)))
    cells = [[_cell(value) for value in row] for row in normalized]
    col_widths = [max(3, *(len(row[index]) for row in cells)) for index in range(width)]
    numeric_columns = [False] * width
    if right_align_numeric:
        for index in range(width):
            values = [row[index].strip() for row in normalized[1:] if row[index].strip()]
            if values:
                try:
                    numeric_columns[index] = all(Decimal(value).is_finite() for value in values)
                except InvalidOperation:
                    numeric_columns[index] = False
    lines = []
    for row_index, row in enumerate(cells):
        rendered = []
        for index, value in enumerate(row):
            if row_index > 0 and numeric_columns[index]:
                rendered.append(value.rjust(col_widths[index]))
            else:
                rendered.append(value.ljust(col_widths[index]))
        lines.append("| " + " | ".join(rendered) + " |")
        if row_index == 0:
            separators = []
            for index in range(width):
                dash = "-" * col_widths[index]
                separators.append((dash + ":") if numeric_columns[index] else dash)
            lines.append("| " + " | ".join(separators) + " |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert CSV data into a Markdown pipe table")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--right-align-numeric", action="store_true", help="right-align columns containing only numeric values")
    args = parser.parse_args(argv)
    try:
        with args.csv_file.open("r", encoding="utf-8-sig", newline="") as source:
            markdown = render(source, args.right_align_numeric)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    sys.stdout.write(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
