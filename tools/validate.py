"""Validate source assets and README locally. Does not run GitHub Actions."""
from pathlib import Path
from html.parser import HTMLParser
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/justinbiahoi05/justinbiahoi05/master/"
SVG = "{http://www.w3.org/2000/svg}"
results = []


def record(name, status, details):
    results.append(dict(check=name, status=status, details=details))
    print(f"{status}: {name} - {details}")


class ProfileHTML(HTMLParser):
    void = {"img", "source", "br", "hr"}
    allowed = void | {"picture", "p", "a", "strong", "sub", "em", "table", "tr", "td", "h3", "details", "summary"}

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
                if value.startswith(RAW + "assets/"):
                    self.paths.append("./" + value.removeprefix(RAW))
                elif value.startswith("./"):
                    self.paths.append(value)
                elif value.startswith("https://"):
                    self.external.append(value)
        # The small contact icons share links with their text labels.
        decorative = attr.get("src") in {f"./assets/pixels/{name}.svg" for name in ("portfolio", "resume", "email")}
        if tag == "img" and ("alt" not in attr or (not decorative and not attr["alt"])):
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
    stills = set()
    files = list((ROOT / "assets").rglob("*.svg"))
    for path in files:
        try:
            xml = ET.parse(path).getroot()
            assert xml.tag == SVG + "svg", "Root is not SVG"
            assert xml.get("viewBox"), "Missing viewBox"
            ids = [e.get("id") for e in xml.iter() if e.get("id")]
            assert len(ids) == len(set(ids)), "Duplicate SVG IDs"
            if path.parent.name == "still":
                stills.add(path.name)
            for e in xml.iter():
                assert e.tag not in {SVG + "script", SVG + "foreignObject", SVG + "image"}, "External or executable SVG content"
                for key, value in e.attrib.items():
                    refs = re.findall(r"url\(#([^)]+)\)", value)
                    if key.endswith("href"):
                        assert value.startswith("#"), "External SVG reference"
                        refs.append(value[1:])
                    assert all(ref in ids for ref in refs), f"Missing internal reference: {refs}"
                if e.tag in {SVG + "animate", SVG + "animateTransform", SVG + "animateMotion"}:
                    if path.parent.name == "still":
                        static_errors.append(str(path.relative_to(ROOT)))
        except (AssertionError, ET.ParseError) as exc:
            svg_errors.append(f"{path.relative_to(ROOT)}: {exc}")
    record("SVG XML, IDs and self-contained references", "FAIL" if svg_errors else "PASS", svg_errors or f"{len(files)} valid assets")
    record("Reduced-motion assets", "FAIL" if static_errors else "PASS", static_errors or f"{len(stills)} static variants have no SMIL animations")

    project_errors = []
    for slug, icon in [("vnc-viewer", "vnc"), ("3hrecorder", "recorder"), ("safebite", "safebite"),
                       ("document-app", "document"), ("authenticator", "lock"), ("follower-reports", "reports"),
                       ("news-aggregator", "news"), ("file-storage", "storage"), ("smart-farm", "farm"), ("smart-trash", "trash")]:
        if not re.search(fr'/projects/{slug}"><img [^>]*src="\./assets/pixels/{icon}\.svg"', readme):
            project_errors.append(f"Missing project illustration for {slug}")
    projects = set(re.findall(r'/en/projects/([\w-]+)', readme))
    if len(projects) != 10:
        project_errors.append(f"Expected ten case studies, found {len(projects)}")
    record("Projects", "FAIL" if project_errors else "PASS", project_errors or "Ten illustrations and ten case studies")
    banners = ["./assets/mobile/han-river.svg", "./assets/han-river.svg"]
    valid = paths[:2] == banners and all(RAW + name[2:] in readme for name in banners) and all(
        (ROOT / name).is_file() and "prefers-reduced-motion: no-preference" in (ROOT / name).read_text(encoding="utf-8")
        for name in banners)
    record("Profile banner", "PASS" if valid else "FAIL", "Desktop and mobile artwork with optional animation")
    try:
        import yaml
        wf = yaml.load((ROOT / ".github/workflows/river-lights.yml").read_text(), Loader=yaml.BaseLoader)
        assert set(wf["on"]) == {"schedule", "workflow_dispatch", "push"}
        assert wf["on"]["push"]["branches"] == ["master"]
        assert wf["permissions"] == {}
        job = wf["jobs"]["generate"]
        assert job["permissions"] == {"contents": "write"}
        assert "refs/heads/master" in job["if"]
        assert wf["concurrency"]["group"] == "river-lights-output"
        steps = job["steps"]
        actions = [s for s in steps if "uses" in s]
        assert len(actions) == 2
        assert all(re.fullmatch(r"[\w.-]+/[\w.-]+@[0-9a-f]{40}", s["uses"]) for s in actions)
        assert actions[0]["with"]["persist-credentials"] == "false"
        assert actions[1]["with"]["target_branch"] == "output"
        assert actions[1]["with"]["keep_history"] == "true"
        assert "/output/river-lights.svg" in readme
        assert "tools/river_lights.py" in steps[1]["run"]
        seasonal = yaml.load((ROOT / ".github/workflows/profile-banner.yml").read_text(), Loader=yaml.BaseLoader)
        update = seasonal["jobs"]["update"]
        assert seasonal["permissions"] == {} and update["permissions"] == {"contents": "write"}
        assert "refs/heads/master" in update["if"]
        assert "assets/{,mobile/}han-river.svg" in update["steps"][-1]["run"]
        record("Workflow YAML and configuration", "PASS", "Pinned actions; master-only generation; daily/manual triggers; minimal contents write; history preserved; matching output URLs")
    except ImportError:
        record("Workflow YAML and configuration", "NOT RUN", "Install PyYAML to validate")
    except (AssertionError, KeyError, ValueError) as exc:
        record("Workflow YAML and configuration", "FAIL", str(exc) or "Workflow contract mismatch")
    try:
        from markdown_it import MarkdownIt
        md = MarkdownIt("commonmark", {"html": True}).enable("table")
        tokens = md.parse(readme)
        assert sum(t.type == "heading_open" for t in tokens) == 4
        html = md.render(readme)
        assert html.count("<details") == 1 and html.count("<summary>") == 1
        more = html.split("<details>", 1)[1].split("</details>", 1)[0]
        assert more.count('<br clear="left">') == 7
        assert "Browse all projects" not in more
        assert html.count('<br clear="left">') == 12
        assert not re.search("[—–]", readme)
        record("Markdown parse", "PASS", "Four headings, three featured projects and seven collapsible projects")
    except ImportError:
        record("Markdown parse", "NOT RUN", "Install markdown-it-py to validate")
    except AssertionError:
        record("Markdown parse", "FAIL", "Unexpected project or section structure")
    record("GitHub Actions execution", "NOT RUN", "This local validator does not execute remote workflows; inspect GitHub Actions separately")
    return int(any(r["status"] == "FAIL" for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
