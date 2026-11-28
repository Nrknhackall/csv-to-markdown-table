import io
import unittest

from csv_to_markdown_table import render


class CsvMarkdownTests(unittest.TestCase):
    def test_basic_table_and_width_alignment(self):
        result = render(io.StringIO("Name,Qty\nTea,2\nLong name,10\n"))
        self.assertEqual(result, "| Name      | Qty |\n| --------- | --- |\n| Tea       | 2   |\n| Long name | 10  |\n")

    def test_pipe_backslash_html_and_newline_escaped(self):
        result = render(io.StringIO('value\n"a|b\\c <x> &\ny"\n'))
        self.assertIn(r"a\|b\\c &lt;x&gt; &amp;<br>y", result)

    def test_right_align_numeric_columns(self):
        result = render(io.StringIO("item,amount\na,2\nb,10\n"), right_align_numeric=True)
        self.assertIn("| ---- | ------: |", result)
        self.assertIn("| a    |      2 |", result)

    def test_long_row_rejected(self):
        with self.assertRaisesRegex(ValueError, "header has 1"):
            render(io.StringIO("a\n1,2\n"))

    def test_empty_csv_rejected(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            render(io.StringIO(""))


if __name__ == "__main__":
    unittest.main()
