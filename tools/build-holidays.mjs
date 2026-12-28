// Run with Node 24 and an installed local copy of the portfolio.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { createRequire, registerHooks } from "node:module";
import { dirname, resolve, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const portfolio = resolve(root, process.argv[2] ?? "../portfolio");
const source = createRequire(join(portfolio, "package.json"));
const ts = source("typescript");
const { createElement } = source("react");
const { renderToStaticMarkup: render } = source("react-dom/server");
const { HOLIDAYS, getHolidayWindow, LUNAR_HOLIDAYS } = source("./src/lib/holidays.ts");
const { hero } = JSON.parse(readFileSync(join(root, "tools/profile.json"), "utf8"));

// Load only the portfolio's illustration components. No build tools run on Actions.
const hooks = registerHooks({
  resolve(specifier, context, next) {
    if (context.parentURL?.endsWith(".tsx") && specifier.startsWith("./")) specifier += ".tsx";
    return next(specifier, context);
  },
  load(url, context, next) {
    if (!url.endsWith(".tsx")) return next(url, context);
    const { outputText } = ts.transpileModule(readFileSync(new URL(url), "utf8"), {
      fileName: fileURLToPath(url),
      compilerOptions: { jsx: ts.JsxEmit.ReactJSX, module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 },
    });
    return { format: "commonjs", source: outputText, shortCircuit: true };
  },
});
const { HolidayArtwork, HolidayMark } = source("./src/components/seasonal/HolidayArtwork.tsx");
hooks.deregister();
const css = readFileSync(join(portfolio, "src/components/seasonal/holidays.css"), "utf8");
const declarations = block => Object.fromEntries([...block.matchAll(/--([\w-]+):\s*(#[\da-f]+);/gi)].map(m => [m[1], m[2]]));
const base = declarations(css.split("}")[0]);
const rules = css.slice(css.indexOf("& .glint"), css.indexOf("& .holiday-particle")).trim().replaceAll("& .", ".");
const frames = css.slice(css.indexOf("@keyframes postcard-glint"), css.indexOf("@keyframes holiday-drift")).trim();
if (!rules || !frames) throw Error("Missing portfolio animation definitions");
const year = Number(process.argv[3]) || new Date().getUTCFullYear() + 1;
const output = join(root, "assets/holidays");
mkdirSync(join(output, "still"), { recursive: true });
const xml = s => s.replaceAll("&", "&amp;").replaceAll("<", "&lt;");
const files = {};
for (const { id, name, title } of HOLIDAYS) {
  const block = css.split('[data-holiday="' + id + '"] {')[1]?.split("}")[0] ?? "";
  const palette = { ...base, ...declarations(block) };
  const { "holiday-bg": bg, "holiday-gold": gold, "holiday-ink": ink } = palette;
  const scene = render(createElement(HolidayArtwork, { id, year }))
    .replace(/^<svg[^>]*>|<\/svg>$/g, "")
    .replaceAll("var(--font-editorial), ", "")
    .replace(/var\(--([\w-]+)\)/g, (_, key) => palette[key])
    .replace("<text ", '<text id="edition" ')
    .replace(/(\.\d{3})\d+/g, "$1")
    .replaceAll("><", ">\n<");
  const mark = render(createElement(HolidayMark, { id })).replace('class="holiday-flower-centre"', 'fill="' + bg + '"');
  const greeting = id === "new-year" ? "A fresh start.\nA bright spark." : title.en;
  const [line1, line2] = greeting.split("\n").map(xml);
  files[id] = { label: name.en, greeting: greeting.replace("\n", " ") };
  for (const mobile of [false, true]) {
    const width = mobile ? 600 : 1200;
    const left = mobile ? 34 : 68;
    const size = mobile ? 34 : 56;
    for (const still of [false, true]) {
      const art = still ? scene.replace(/ style="animation-delay:[^"]*"/g, "") : scene;
      const file = (still ? "still/" : "") + (mobile ? "mobile-" : "") + id + ".svg";
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="420" viewBox="0 0 ${width} 420" role="img" aria-labelledby="title description" color="${gold}">
<title id="title">${xml(hero.name)} | ${xml(name.en)}</title>
<desc id="description">${xml(hero.tagline)}, ${xml(hero.coordinates)}. ${line1} ${line2}</desc>
${still ? "" : `<style>
@media (prefers-reduced-motion: no-preference) {
  ${rules}
}
${frames}
</style>`}
<defs>
  <clipPath id="frame"><rect width="${width}" height="420" rx="18"/></clipPath>
  <linearGradient id="shade">
    <stop offset="${mobile ? ".25" : ".32"}" stop-color="${bg}"/>
    <stop offset="${mobile ? ".49" : ".46"}" stop-color="${bg}" stop-opacity=".93"/>
    <stop offset="${mobile ? ".66" : ".60"}" stop-color="${bg}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="base" x2="0" y2="1">
    <stop offset=".56" stop-color="${bg}" stop-opacity="0"/>
    <stop offset=".75" stop-color="${bg}"/>
    <stop offset="1" stop-color="${bg}"/>
  </linearGradient>
</defs>
<g clip-path="url(#frame)">
<rect width="${width}" height="420" fill="${bg}"/>
<g transform="${mobile ? "translate(60 0) scale(.93)" : "translate(310 0) scale(1.237)"}">
${art}
</g>
<rect width="${width}" height="420" fill="url(#shade)"/>
${mobile ? '<rect width="600" height="420" fill="url(#base)"/>' : ""}
<rect x="12" y="12" width="${width-24}" height="396" rx="10" stroke="${ink}" stroke-opacity=".32" fill="none"/>
<g transform="translate(${left} 54)" fill="${gold}">${mark}</g>
<g font-family="Arial,sans-serif" fill="${gold}" font-weight="bold">
  <text x="${left+34}" y="73" font-size="${mobile ? 15 : 18}" letter-spacing="1.5">${xml(name.en.toUpperCase())}</text>
</g>
<g font-family="Georgia, 'Times New Roman', serif" fill="${ink}">
  <text x="${left}" y="${mobile ? 142 : 164}" font-size="${size}">${line1}</text>
  <text x="${left}" y="${mobile ? 185 : 228}" font-size="${size}" font-style="italic" fill="${gold}">${line2}</text>
  <path d="M${left} ${mobile ? 245 : 276}h80l6-5 6 5-6 5-6-5h50" stroke="${gold}" fill="none"/>
  <text x="${left}" y="${mobile ? 330 : 337}" font-size="${mobile ? 47 : 49}" font-style="italic" font-weight="bold">${xml(hero.name)}</text>
</g>
<text x="${left}" y="373" font-family="Arial,sans-serif" font-weight="bold" font-size="${mobile ? 15 : 14}" letter-spacing="1.1" fill="${ink}">${xml(hero.tagline.toUpperCase())}</text>
</g>
</svg>\n`;
      writeFileSync(join(output, file), svg);
    }
  }
}

// Solar dates repeat indefinitely. Preserve Vietnam-specific lunar dates from the portfolio.
for (const [id, event] of Object.entries(files)) {
  if (id === "tet" || id === "mid-autumn") {
    event.windows = Object.keys(LUNAR_HOLIDAYS).map(y => {
      const { start, end } = getHolidayWindow(id, Number(y));
      return [start, end];
    });
  } else {
    const { start, end } = getHolidayWindow(id, 2027);
    event.annual = [start.slice(5), end.slice(5)];
  }
}
writeFileSync(join(root, "tools/holidays.json"), JSON.stringify(files, null, 2) + "\n");
