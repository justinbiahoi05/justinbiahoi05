"""Render the actual README into a local GitHub-style preview; never publishes."""
import argparse
from base64 import b64encode
from datetime import date, datetime
import http.server
import json
import os
from pathlib import Path
import re
import subprocess

from profile_banner import EVENTS, VIETNAM
from river import banner
from river_lights import lights

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/justinbiahoi05/justinbiahoi05/"


def build():
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        raise SystemExit("Install the preview tool: python -m pip install markdown-it-py==4.3.0")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    fragments = {}

    def heading_open(renderer, tokens, index, options, env):
        # Mirror GitHub fragments for this README's Markdown headings so local
        # navigation works without adding scripts or manual anchors to the profile.
        slug = re.sub(r"[^\w -]", "", tokens[index + 1].content.lower()).replace(" ", "-")
        occurrence = fragments.get(slug, 0)
        fragments[slug] = occurrence + 1
        tokens[index].attrSet("id", f"{slug}-{occurrence}" if occurrence else slug)
        return renderer.renderToken(tokens, index, options, env)

    md.add_render_rule("heading_open", heading_open)
    body = md.render(readme)

    # Package the artwork for offline review, including the last fetched graph
    # when available. Only the preview uses data URIs.
    def embed(match):
        attr, src = match.groups()
        if src.startswith(RAW + "master/assets/"):
            src = "./" + src.removeprefix(RAW + "master/")
        if src.startswith("./assets/"):
            content = (ROOT / src).read_bytes()
        elif src.startswith(RAW + "output/"):
            try:
                content = subprocess.check_output(
                    ["git", "show", "origin/output:" + src.split("/")[-1]],
                    cwd=ROOT, stderr=subprocess.DEVNULL)
            except (OSError, subprocess.CalledProcessError):
                sample = json.loads((ROOT / "tools/calendar-sample.json").read_text())
                content = lights(date.fromisoformat(sample["start"]), list(map(int, sample["levels"]))).encode()
        else:
            return match[0]
        return f'{attr}="data:image/svg+xml;base64,{b64encode(content).decode()}"'

    body = re.sub(r'\b(src|srcset)="([^"]+)"', embed, body)
    body = body.replace('href="./', 'href="../')
    template = (ROOT / "tools/preview-template.html").read_text(encoding="utf-8")
    # Choose a holiday here without changing the working tree or system date.
    scenes = {}
    today = datetime.now(VIETNAM).date()
    year = today.year + (today.month == 12)
    for key in [None, *EVENTS]:
        for time in ("morning", "afternoon", "night"):
            scenes[(key or "regular") + time] = [
                "data:image/svg+xml;base64," + b64encode(banner(mobile, key, year, time).encode()).decode()
                for mobile in (False, True)
            ]
    template = template.replace("__SCENES__", json.dumps(scenes))
    template = template.replace("__EVENTS__", json.dumps(EVENTS))
    output = ROOT / "docs" / "preview.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(template.replace("__README__", body), encoding="utf-8", newline="\n")
    print("Built docs/preview.html from README.md")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    build()
    if args.serve:
        os.chdir(ROOT)
        server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), http.server.SimpleHTTPRequestHandler)
        print(f"Preview: http://127.0.0.1:{args.port}/docs/preview.html (Ctrl+C to stop)", flush=True)
        server.serve_forever()
