import json
import runpy
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills"


def check(name, data):
    return runpy.run_path(str(ROOT / name / "scripts/run.py"))["analyze"](data)


class BatchTwo(unittest.TestCase):
    def test_examples(self):
        scripts = list(ROOT.glob("*/scripts/run.py"))
        self.assertGreaterEqual(len(scripts), 12)
        for script in scripts:
            with self.subTest(skill=script.parents[1].name):
                folder = script.parents[1]
                sample = next((folder / "references").glob("sample.*"))
                output = subprocess.check_output([sys.executable, str(script), str(sample)])
                self.assertEqual(json.loads(output), json.loads((folder / "references/result.json").read_text()))

    def test_invalid_time(self):
        with self.assertRaises(ValueError):
            check("stage-camera-director", dict(marks=[dict(second=0, xyz=[0]*3)]*2))

    def test_reverse_twice(self):
        data = dict(low=1, high=7, items=["x"], reverse=["x"], rows=[dict(id="a", x=2)])
        first = check("survey-data-cleaner", data)
        self.assertEqual(first[0]["values"]["x"], 6)
        data["rows"][0].update(first[0]["values"])
        self.assertEqual(check("survey-data-cleaner", data)[0]["values"]["x"], 2)

    def test_zero_total(self):
        self.assertTrue(check("statistical-results-checker", [dict(id="a", count=0, total=0)])[0]["invalid_count"])

    def test_hidden_identifier(self):
        row = check("interview-coding", dict(redact=["J.L."], excerpts=["j.l. cue"], codes={}))[0]
        self.assertEqual(row["excerpt"], "[redacted] cue")

    def test_case_sensitive_paths(self):
        output = check("release-regression-planner", dict(paths=["web/X"], rules={"Web/*": ["test"]}))
        self.assertEqual(output["unmapped"], ["web/X"])

    def test_duplicate_rules(self):
        output = check("release-regression-planner", dict(paths=["Web/X"], rules={"Web/*": ["a"], "*": ["a"]}))
        self.assertEqual(output["planned"], ["a"])

    def test_unique_comments(self):
        self.assertEqual(check("product-feedback-clustering", dict(threshold=.5, texts=["A","B"])), [[1],[2]])
