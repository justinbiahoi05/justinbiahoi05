"""Render the actual README into a local GitHub-style preview; never publishes."""
from pathlib import Path
import argparse
import http.server
import os
import re

ROOT = Path(__file__).resolve().parents[1]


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
    # The preview lives one directory below README.md. Resolve local assets
    # explicitly; a <base> element would also redirect same-page fragment links.
    body = re.sub(r'\b(src|srcset|href)="\./([^\"]*)"', r'\1="../\2"', body)
    template = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dang Hoang Huy | Software Developer - README preview</title>
<style>
:root { color-scheme: light dark; --bg:#fff; --fg:#1f2328; --muted:#59636e; --line:#d1d9e0; --link:#0969da; --subtle:#f6f8fa; }
@media(prefers-color-scheme:dark) { :root { --bg:#0d1117; --fg:#f0f6fc; --muted:#9198a1; --line:#3d444d; --link:#4493f8; --subtle:#151b23; } }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; }
.preview-note { max-width:1012px; margin:20px auto 0; padding:0 32px; color:var(--muted); font-size:13px; }
.markdown-body { max-width:1012px; margin:20px auto; padding:32px; border:1px solid var(--line); border-radius:6px; overflow-wrap:break-word; }
a { color:var(--link); text-decoration:none; } a:hover { text-decoration:underline; }
p { margin:0 0 16px; } table { margin-top:0; margin-bottom:16px; } h2 { margin:24px 0 16px; padding-bottom:.3em; border-bottom:1px solid var(--line); font-size:1.5em; font-weight:600; }
h3 { margin:24px 0 16px; font-size:1.25em; font-weight:600; } h3:first-child { margin-top:0; }
img { max-width:100%; height:auto; vertical-align:middle; } picture { display:block; margin-bottom:16px; }
table { border-spacing:0; border-collapse:collapse; display:block; width:max-content; max-width:100%; overflow:auto; }
th,td { border:1px solid var(--line); padding:6px 13px; } th { font-weight:600; } tr:nth-child(2n) { background:var(--subtle); }
td p:last-child { margin-bottom:0; } td img { display:block; } sub { color:var(--muted); font-size:12px; }
details { margin:0 0 16px; } summary { cursor:pointer; } details[open]>summary { margin-bottom:16px; }
hr { height:4px; padding:0; margin:24px 0; background:var(--line); border:0; }
@media(max-width:600px) { .preview-note { padding:0 16px; } .markdown-body { margin:16px 0; padding:16px; border-left:0; border-right:0; } }
</style>
</head>
<body>
<p class="preview-note">Local preview of README.md · Approximates GitHub styling; GitHub sanitization and image caching may differ.</p>
<article class="markdown-body">__README__</article>
</body></html>
'''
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
