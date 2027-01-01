"""Offline checks for the published profile, artwork and automation."""
from html.parser import HTMLParser
import re
import unittest
from xml.etree import ElementTree as ET

from profile_banner import ROOT, RAW

README = (ROOT / "README.md").read_text(encoding="utf-8")
SVG = "{http://www.w3.org/2000/svg}"


class ProfileHTML(HTMLParser):
    void = {"img", "source", "br", "hr"}
    allowed = void | {"picture", "p", "a", "strong", "sub", "em", "table", "tr", "td", "h3", "details", "summary"}
    decorative = {f"./assets/pixels/{name}.svg" for name in ("portfolio", "resume", "email")}

    def __init__(self):
        super().__init__()
        self.stack, self.paths = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.allowed:
            raise ValueError(f"Unsupported README tag: {tag}")
        if tag not in self.void:
            self.stack.append(tag)
        for name, value in attrs:
            if name.startswith("on") or name in {"style", "class"}:
                raise ValueError(f"Unsupported attribute: {name}")
            if name in {"src", "srcset", "href"}:
                self.paths.append(value)
        attr = dict(attrs)
        if tag == "img" and ("alt" not in attr or not attr["alt"] and attr["src"] not in self.decorative):
            raise ValueError(f"Missing image description: {attr['src']}")

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            raise ValueError(f"Unbalanced HTML: {tag}")


class ProfileChecks(unittest.TestCase):
    def test_readme(self):
        parser = ProfileHTML()
        parser.feed(README)
        parser.close()
        self.assertFalse(parser.stack)
        self.assertEqual(parser.paths[:2], [RAW + "master/assets/" + p for p in ("mobile/han-river.svg", "han-river.svg")])
        self.assertIn(RAW + "output/river-lights.svg", parser.paths)
        paths = parser.paths + re.findall(r"\]\((\./[^)]+)\)", README)
        for link in paths:
            path = link.removeprefix(RAW + "master/")
            if link.startswith(("./", RAW + "master/")):
                self.assertTrue((ROOT / path).is_file(), path)
        self.assertNotRegex(README, r"\{\{|Jane Doe|jane\.dev|JANEDOE|[—–]")

    def test_projects(self):
        projects = re.findall(r'/projects/([\w-]+)"><img [^>]*src="\./assets/pixels/(\w+)\.svg"', README)
        self.assertEqual(len(projects), 10)
        self.assertEqual({slug for slug, _ in projects}, set(re.findall(r"/en/projects/([\w-]+)", README)))
        self.assertEqual(len({icon for _, icon in projects}), 10)

    def test_assets(self):
        for path in (ROOT / "assets").rglob("*.svg"):
            with self.subTest(path=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn(path.relative_to(ROOT).as_posix(), README, "Unused profile artwork")
                self.assertNotRegex(text, r"\{\{[^}]+\}\}|Jane Doe|jane\.dev|JANEDOE")
                if path.name == "han-river.svg":
                    self.assertIn("prefers-reduced-motion: no-preference", text)
                root = ET.fromstring(text)
                self.assertEqual(root.tag, SVG + "svg")
                self.assertTrue(root.get("viewBox"))
                ids = [e.get("id") for e in root.iter() if e.get("id")]
                self.assertEqual(len(ids), len(set(ids)))
                for node in root.iter():
                    self.assertNotIn(node.tag, {SVG + "script", SVG + "foreignObject", SVG + "image"})
                    for key, value in node.attrib.items():
                        if key.endswith("href"):
                            self.assertTrue(value.startswith("#") and value[1:] in ids, value)
                        for ref in re.findall(r"url\(([^)]+)\)", value):
                            self.assertTrue(ref.startswith("#") and ref[1:] in ids, ref)

    def test_workflows(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("Install PyYAML to validate workflow configuration")
        for name, job_id in (("profile-banner", "update"), ("river-lights", "generate")):
            path = ROOT / ".github/workflows" / f"{name}.yml"
            workflow = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
            job = workflow["jobs"][job_id]
            self.assertEqual(set(workflow["on"]), {"schedule", "workflow_dispatch", "push"})
            self.assertEqual(workflow["on"]["push"]["branches"], ["master"])
            self.assertEqual(workflow["permissions"], {})
            self.assertEqual(job["permissions"], {"contents": "write"})
            self.assertIn("refs/heads/master", job["if"])
            steps = job["steps"]
            for step in steps:
                if "uses" in step:
                    self.assertRegex(step["uses"], r"^[\w.-]+/[\w.-]+@[0-9a-f]{40}$")
            if name == "profile-banner":
                self.assertIn("tools/art/*.txt", workflow["on"]["push"]["paths"])
                self.assertIn("assets/{,mobile/}han-river.svg", steps[-1]["run"])
            else:
                self.assertEqual(workflow["concurrency"]["group"], "river-lights-output")
                self.assertEqual(steps[0]["with"]["persist-credentials"], "false")
                self.assertIn("tools/river_lights.py", steps[1]["run"])
                self.assertEqual(steps[-1]["with"]["target_branch"], "output")
                self.assertEqual(steps[-1]["with"]["keep_history"], "true")

    def test_markdown(self):
        try:
            from markdown_it import MarkdownIt
        except ImportError:
            self.skipTest("Install markdown-it-py to validate rendering")
        html = MarkdownIt("commonmark", {"html": True}).enable("table").render(README)
        self.assertEqual(html.count("<h2>"), 4)
        self.assertEqual(html.count("<details>"), 1)
        self.assertEqual(html.count("<summary>"), 1)
        more = html.split("<details>")[1].split("</details>")[0]
        self.assertEqual(more.count('<br clear="left">'), 7)
        self.assertNotIn("Browse all projects", more)
        self.assertEqual(html.count('<br clear="left">'), 12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
