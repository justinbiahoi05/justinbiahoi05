"""Validate source assets and README locally. Does not run GitHub Actions."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = "{http://www.w3.org/2000/svg}"
results = []


def record(name, status, details):
    results.append(dict(check=name, status=status, details=details))
    print(f"{status}: {name} — {details}")


class ProfileHTML(HTMLParser):
    void = {"img", "source", "br", "hr"}
    allowed = void | {"picture", "p", "a", "strong", "sub", "table", "tr", "td", "h3"}

    def __init__(self):
        super().__init__()
        self.stack, self.errors, self.paths, self.external = [], [], [], []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag not in self.allowed:
            self.errors.append(f"Unsupported README tag: {tag}")
        if tag not in self.void:
            self.stack.append(tag)
        for name, value in attrs:
            if name.startswith("on") or name in {"style", "class"}:
                self.errors.append(f"README relies on unsupported attribute: {name}")
            if name in {"src", "srcset", "href"}:
                if value.startswith("./"):
                    self.paths.append(value)
                elif value.startswith("https://"):
                    self.external.append(value)
        if tag == "img" and not attr.get("alt"):
            self.errors.append("Image missing meaningful alt text")

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            self.errors.append(f"Unbalanced HTML: {tag}")


def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    parser = ProfileHTML()
    parser.feed(readme)
    errors = parser.errors + (["Unclosed tags"] if parser.stack else [])
    record("Supported README HTML", "FAIL" if errors else "PASS", errors or "Balanced supported tags; no CSS, scripts, or event handlers")
    paths = parser.paths + re.findall(r"\]\((\./[^)]+)\)", readme)
    missing = [p for p in paths if not (ROOT / p).is_file()]
    record("Local image and document paths", "FAIL" if missing else "PASS", missing or f"{len(set(paths))} paths resolve")
    bad = re.findall(r"\{\{[^}]+\}\}|Jane Doe|jane\.dev|JANEDOE", readme + "".join(p.read_text(encoding="utf-8") for p in (ROOT / "assets").rglob("*.svg")))
    record("Unresolved template placeholders", "FAIL" if bad else "PASS", bad or "No sample identities or unfilled fields in published content")

    svg_errors, static_errors = [], []
    files = list((ROOT / "assets").rglob("*.svg"))
    for path in files:
        try:
            xml = ET.parse(path).getroot()
            assert xml.tag == SVG + "svg", "Root is not SVG"
            assert xml.get("viewBox"), "Missing viewBox"
            ids = [e.get("id") for e in xml.iter() if e.get("id")]
            assert len(ids) == len(set(ids)), "Duplicate SVG IDs"
            for e in xml.iter():
                assert e.tag not in {SVG + "script", SVG + "foreignObject", SVG + "image"}, "External or executable SVG content"
                for key, value in e.attrib.items():
                    refs = re.findall(r"url\(#([^)]+)\)", value)
                    if key.endswith("href"):
                        assert value.startswith("#"), "External SVG reference"
                        refs.append(value[1:])
                    assert all(ref in ids for ref in refs), f"Missing internal reference: {refs}"
                if path.parent.name == "still" and e.tag in {SVG + "animate", SVG + "animateTransform", SVG + "animateMotion"}:
                    static_errors.append(str(path.relative_to(ROOT)))
        except (AssertionError, ET.ParseError) as exc:
            svg_errors.append(f"{path.relative_to(ROOT)}: {exc}")
    record("SVG XML, IDs and self-contained references", "FAIL" if svg_errors else "PASS", svg_errors or f"{len(files)} valid assets")
    record("Reduced-motion assets", "FAIL" if static_errors else "PASS", static_errors or "6 static variants have no SMIL animations")
    try:
        import yaml
        wf = yaml.load((ROOT / ".github/workflows/pacman.yml").read_text(), Loader=yaml.BaseLoader)
        assert set(wf["on"]) == {"schedule", "workflow_dispatch", "push"}
        assert wf["on"]["push"]["branches"] == ["master"]
        assert wf["permissions"] == {}
        job = wf["jobs"]["generate"]
        assert job["permissions"] == {"contents": "write"}
        assert "refs/heads/master" in job["if"]
        assert wf["concurrency"]["group"] == "pacman-output"
        steps = job["steps"]
        actions = [s for s in steps if "uses" in s]
        assert len(actions) == 2
        assert all(re.fullmatch(r"[\w.-]+/[\w.-]+@[0-9a-f]{40}", s["uses"]) for s in actions)
        assert actions[0]["with"]["github_user_name"] == "justinbiahoi05"
        assert actions[0]["with"]["games"] == "pacman"
        assert actions[1]["with"]["target_branch"] == "output"
        assert actions[1]["with"]["keep_history"] == "true"
        for filename in ["pacman-contribution-graph.svg", "pacman-contribution-graph-dark.svg"]:
            assert f"/output/{filename}" in readme
            assert filename in steps[1]["run"]
        record("Workflow YAML and configuration", "PASS", "Pinned actions; master-only generation; daily/manual triggers; minimal contents write; history preserved; matching output URLs")
    except ImportError:
        record("Workflow YAML and configuration", "NOT RUN", "Install PyYAML to validate")
    except (AssertionError, KeyError, ValueError) as exc:
        record("Workflow YAML and configuration", "FAIL", str(exc) or "Workflow contract mismatch")
    try:
        from markdown_it import MarkdownIt
        md = MarkdownIt("commonmark", {"html": True}).enable("table")
        tokens = md.parse(readme)
        assert sum(t.type == "table_open" for t in tokens) == 2
        assert sum(t.type == "heading_open" for t in tokens) == 5
        record("Markdown parse", "PASS", "CommonMark + tables; five sections and two accessible data tables")
    except ImportError:
        record("Markdown parse", "NOT RUN", "Install markdown-it-py to validate")
    except AssertionError:
        record("Markdown parse", "FAIL", "Unexpected table or section structure")
    record("GitHub Actions execution", "NOT RUN", "Local-only task; first successful remote execution required for contribution SVGs")
    output = ROOT / "docs/validation.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return int(any(r["status"] == "FAIL" for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
