"""An unavailable snapshot or book is missing evidence, not a zero reader count."""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import compare_history
import fanqie_rank_scout as scout


class CoverageTest(unittest.TestCase):
    def test_missing_file_and_zero_are_distinct(self):
        board = scout.BOARDS["male-new"]
        with tempfile.TemporaryDirectory() as root:
            snapshot = {"scans": [{"board": board, "rows": [{"category": "test", "median_read": 0}]}]}
            (Path(root) / "2026-12-05.json").write_text(json.dumps(snapshot), encoding="utf-8")
            args = ["--board", "male-new", "--category", "test", "--days", "2", "--directory", root]
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(compare_history.main(args + ["--end", "2026-12-05"]), 0)
            data = json.loads(output.getvalue())
            self.assertEqual(data["observed_days"], 1)
            self.assertEqual([day["median_read"] for day in data["days"]], [None, 0])
            self.assertIn("missing", data["days"][0])
            with redirect_stdout(io.StringIO()):
                self.assertEqual(compare_history.main(args + ["--end", "2026-12-03"]), 1)

    def test_unusable_board(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(scout.scan_board({}, scout.BOARDS["male-new"]), 1)
            with patch.object(scout, "http_get", return_value=""):
                self.assertEqual(scout.main(["-r", "1_1_262", "--json"]), 1)
