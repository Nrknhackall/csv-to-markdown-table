# CSV to Markdown Table

Convert CSV rows into a width-aligned Markdown pipe table. Pipe characters, backslashes, HTML metacharacters, and embedded newlines are escaped or rendered safely for table cells. Optional numeric alignment right-aligns columns containing only numeric values.

```powershell
python csv_to_markdown_table.py data.csv --right-align-numeric
```

Requires Python 3.10+ and the standard library only. Output is written to standard output; the CSV file is never changed. Exit status is 0 on success and 2 for invalid input.

Run tests with `python -m unittest discover -s tests -v`.
