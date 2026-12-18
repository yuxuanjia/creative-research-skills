import base64
import csv
import json
import re
import runpy
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def helper(path, name):
    return runpy.run_path(str(SKILLS / path))[name]


class Catalog(unittest.TestCase):
    def test_bilingual_guides(self):
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        for folder in SKILLS.glob("*/SKILL.md"):
            name = folder.parent.name
            guide = folder.with_name("README.md").read_text(encoding="utf-8")
            self.assertIn(f"(skills/{name}/)", home)
            self.assertIn("中文使用方法", guide)
            self.assertIn("How to use", guide)
            self.assertGreaterEqual(guide.count("$" + name), 2)

    def test_documentation_links(self):
        for md in [ROOT / "README.md", *SKILLS.glob("*/*.md")]:
            for href in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', md.read_text(encoding="utf-8")):
                link = "".join(href)
                if not link.startswith(("https:", "#")):
                    self.assertTrue((md.parent / link).exists(), link)

    def test_cues(self):
        check = helper("stage-lighting-designer/scripts/cues.py", "check")
        cue = dict(cue="1", group="a", start_s=0, fade_s=2, level_pct=50)
        self.assertEqual(len(list(check([cue, dict(cue, cue="2", start_s=1)]))), 1)
        self.assertEqual(list(check([cue, dict(cue, group="b")])), [])

    def test_timing(self):
        timeline = helper("storyboard-to-remotion/scripts/timeline.py", "timeline")
        path = SKILLS / "storyboard-to-remotion"
        with (path / "shots.csv").open() as stream:
            self.assertEqual(timeline(csv.DictReader(stream), 30), json.loads((path / "timeline.json").read_text()))
        shots = timeline([dict(title="a", seconds="0.15")] * 10, 30)
        self.assertEqual(sum(s["frames"] for s in shots["shots"]), 45)

    def test_files(self):
        manifest = helper("research-reproducibility/scripts/manifest.py", "manifest")
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "data").write_text("a")
            (p / "sub").mkdir()
            with self.assertRaises(ValueError):
                manifest(p / "sub", ["../data"])
            first = manifest(p, ["data"])
            (p / "data").write_text("b")
            self.assertNotEqual(first, manifest(p, ["data"]))

    def test_copy(self):
        compare = helper("app-store-localization/scripts/compare.py", "compare")
        row = dict(locale="en", field="title", source="{price}", target="Free", limit="3")
        self.assertEqual(len(list(compare([row]))), 2)

    def test_svg(self):
        layout = helper("app-screenshot-builder/scripts/layout.py", "layout")
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII=")
        svg = ET.fromstring(layout(png, "A & B", 1320, 2868))
        self.assertEqual(svg[1].text, "A & B")
        self.assertEqual(svg[2].get("width"), svg[2].get("height"))
