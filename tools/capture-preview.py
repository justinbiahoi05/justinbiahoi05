"""Capture the actual local README preview; requires optional Playwright + Chromium."""
from pathlib import Path
import json
import os
import sys
import io

ROOT = Path(__file__).resolve().parents[1]


def main():
    try:
        from playwright.sync_api import sync_playwright
        from PIL import Image, ImageChops
    except ImportError:
        raise SystemExit("Install optional screenshot tools: python -m pip install playwright Pillow")
    browsers = [
        os.environ.get("COSMIC_BROWSER"),
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    ]
    executable = next((p for p in browsers if p and Path(p).is_file()), None)
    output = ROOT / "docs/screenshots"
    output.mkdir(parents=True, exist_ok=True)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=executable, headless=True)
        for width in (1440, 390):
            for theme in ("light", "dark"):
                page = browser.new_page(viewport={"width": width, "height": 1000}, color_scheme=theme, device_scale_factor=1)
                # output does not exist before first Actions run. Avoid remote requests
                # in the local capture; leave the real <img> and fallback alt visible.
                page.route("https://raw.githubusercontent.com/**", lambda route: route.abort())
                page.goto((ROOT / "docs/preview.html").as_uri(), wait_until="load")
                page.wait_for_timeout(1500)
                images = page.locator(".markdown-body img").evaluate_all("""els => els.map(e => ({
                    src:e.getAttribute('src'), selected:e.currentSrc.split('/assets/').pop(),
                    loaded:e.complete && e.naturalWidth>0,
                    width:Math.round(e.getBoundingClientRect().width),
                    height:Math.round(e.getBoundingClientRect().height)
                }))""")
                overflow = page.evaluate("document.documentElement.scrollWidth > innerWidth")
                screenshot = f"{width}-{theme}.jpg"
                page.screenshot(path=str(output / screenshot), full_page=True, type="jpeg", quality=86)
                failures = [im for im in images if im["src"].startswith("./assets/") and not im["loaded"]]
                results.append({"check": f"Embedded images / {width}px / {theme}", "status": "FAIL" if failures or overflow else "PASS", "horizontalOverflow": overflow, "images": images, "screenshot": f"docs/screenshots/{screenshot}"})
                page.emulate_media(reduced_motion="reduce")
                page.wait_for_timeout(300)
                selected = page.locator("picture img").evaluate_all("els => els.slice(0,3).map(e=>e.currentSrc)")
                results.append({"check": f"Reduced motion / {width}px / {theme}", "status": "PASS" if all('/still/' in src for src in selected) else "FAIL"})
                page.close()
        # Inspect source geometry at several animation phases. Screenshots above
        # exercise SVG as <img>; direct documents provide SVG text bounding APIs.
        geometry = []
        for file in sorted((ROOT / "assets").glob("*.svg")):
            page = browser.new_page()
            page.goto(file.as_uri(), wait_until="load")
            for second in ([0, 11, 22, 33, 43] if file.stem == "tech-sphere" else [0]):
                clipped = page.evaluate("""second => {
                    const svg=document.documentElement; svg.pauseAnimations(); svg.setCurrentTime(second);
                    const v=svg.viewBox.baseVal;
                    return [...document.querySelectorAll('text')].filter(e=>e.textContent.trim()).flatMap(e=>{
                        const b=e.getBBox(),m=e.getCTM();
                        const points=[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]]
                          .map(([x,y])=>new DOMPoint(x,y).matrixTransform(m));
                        const root=svg.getCTM().inverse();const local=points.map(p=>p.matrixTransform(root));
                        const outside=local.some(p=>p.x<v.x-1||p.y<v.y-1||p.x>v.x+v.width+1||p.y>v.y+v.height+1);
                        return outside?[e.textContent]:[];
                    });
                }""", second)
                geometry.append({"file": file.name, "time": second, "clippedText": clipped})
            page.close()
        results.append({"check": "Desktop SVG text geometry", "status": "FAIL" if any(g["clippedText"] for g in geometry) else "PASS", "samples": geometry})
        animation_results = []
        page = browser.new_page(viewport={"width": 1440, "height": 1000}, color_scheme="dark", reduced_motion="no-preference")
        page.route("https://raw.githubusercontent.com/**", lambda route: route.abort())
        page.goto((ROOT / "docs/preview.html").as_uri(), wait_until="load")
        for reduced in (False, True):
            if reduced:
                page.emulate_media(reduced_motion="reduce")
                page.wait_for_timeout(400)
            for name in ("aurora-veil", "neural-pulse-lattice", "tech-sphere"):
                node = page.locator(f'img[src="./assets/{name}.svg"]')
                node.scroll_into_view_if_needed()
                page.wait_for_timeout(150)
                box = node.bounding_box()
                before = page.screenshot(clip=box)
                page.wait_for_timeout(1200 if not reduced else 500)
                after = page.screenshot(clip=box)
                # Alpha is identical in both frames. RGBA getbbox() can inspect
                # only that empty alpha band and incorrectly report no change.
                first = Image.open(io.BytesIO(before)).convert("RGB")
                second = Image.open(io.BytesIO(after)).convert("RGB")
                changed = ImageChops.difference(first, second).getbbox() is not None
                animation_results.append({"check": f"{name} / {'reduced-motion stability' if reduced else 'embedded animation'}", "status": "PASS" if changed != reduced else "FAIL"})
        results.extend(animation_results)
        (ROOT / "docs/animation-validation.json").write_text(json.dumps(animation_results, indent=2) + "\n", encoding="utf-8")
        browser.close()
    (ROOT / "docs/visual-validation.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for result in results:
        print(f"{result['status']}: {result['check']}")
        if result["status"] == "FAIL":
            print(json.dumps(result, ensure_ascii=False))
    return int(any(result["status"] == "FAIL" for result in results))


if __name__ == "__main__":
    sys.exit(main())
