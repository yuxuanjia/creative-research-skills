import runpy
import unittest
import json
from pathlib import Path

skills = Path(__file__).resolve().parents[1] / "skills"
audit = runpy.run_path(str(skills / "chart-data-audit/scripts/audit.py"))["audit"]
release = skills / "app-release-review"
review = runpy.run_path(str(release / "scripts/review.py"))["review"]


class Examples(unittest.TestCase):
    def test_missing_rows(self):
        out = audit({0: 1, 1: None, 3: 4, 4: 2}, {0: 1, 1: 2, 2: 3, 3: 3})
        self.assertEqual(out["missing_runs"], [[1, 2, 2]])
        self.assertEqual(out["extra_x"], [4])
        self.assertEqual(out["mae"], 0.5)

    def test_no_matches(self):
        self.assertIsNone(audit({1: 0}, {2: 1})["mae"])

    def test_no_reference(self):
        self.assertNotIn("mae", audit({1: 1}))

    def test_release(self):
        data = json.loads((release / "references/example.json").read_text(encoding="utf-8"))
        self.assertEqual(len(review(data)), 3)
        data["extensions"][0]["build"] = "17"
        zh = data["locales"]["zh-Hans"]
        zh["privacy"] = "https://example.org/privacy"
        zh["claims"] = [{"text": "手动记价", "evidence": "manual-entry.png"}]
        self.assertEqual(review(data), [])


class WorkflowTests(unittest.TestCase):
    def test_diagram(self):
        import csv
        import xml.etree.ElementTree as ET
        folder = skills / "script-to-blocking"
        plot = runpy.run_path(str(folder / "scripts/plot.py"))["plot"]
        with (folder / "references/scene.csv").open(encoding="utf-8") as source:
            svg = plot(csv.DictReader(source))
        self.assertEqual(len(ET.fromstring(svg)), 3)
        self.assertEqual(svg, (folder / "references/rehearsal.svg").read_text().strip())
        with self.assertRaises(ValueError):
            plot([dict(cue="A", role="B", x=101, y=0)])

    def test_unanswered(self):
        check = runpy.run_path(str(skills / "reviewer-response/scripts/check.py"))["check"]
        item = dict(id="A", status="pending")
        self.assertEqual(list(check(["A", "B"], [item])), ["Unresolved: A", "Missing: B"])

    def test_planned_coverage(self):
        coverage = runpy.run_path(str(skills / "prd-to-test-cases/scripts/coverage.py"))["coverage"]
        item = dict(case="1", requirement="A", given="empty", action="add", expected="1")
        self.assertEqual(coverage(["A", "B"], [item]), {"A": 1, "B": 0})
        with self.assertRaises(ValueError):
            coverage(["A"], [item, item])
