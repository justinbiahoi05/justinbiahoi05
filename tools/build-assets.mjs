// Cosmic Engineer adaptations of Awesome GitHub Profile, MIT; see ATTRIBUTION.md.
// Original sources stay untouched in vendor/. Text uses the official fill engine.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join, dirname } from 'node:path';
import { fillSvg, svgFields, slotProblems } from './vendor/fill-core.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const values = JSON.parse(readFileSync(join(root, 'tools/profile.json'), 'utf8'));
const read = name => readFileSync(join(root, 'tools/vendor', name), 'utf8');
const mono = "'JetBrains Mono', 'Cascadia Code', ui-monospace, monospace";
const sans = "'Segoe UI', system-ui, sans-serif";
const text = (x, y, size, content, color = '#CAD5E8', extra = '') =>
  `<text x="${x}" y="${y}" font-size="${size}" fill="${color}" ${extra}>${content}</text>`;
const slot = (x, y, size, token, max, color, extra = '') =>
  text(x, y, size, '', color, `data-slot="${token}" data-max="${max}" ${extra}`);
const sourceComment = '<!-- Adapted from Awesome GitHub Profile b065d891d661cdaacff4e6a0be643199698931c1. MIT: ../licenses/awesome-github-profile-MIT.txt -->';

function frame(svg, title, description, height = 420) {
  svg = svg.replace(/role="img" aria-label="[^"]*"/, 'role="img" aria-labelledby="title description"');
  svg = svg.replace(/(<svg[^>]*>)/, `$1\n${sourceComment}\n<title id="title">${title}</title><desc id="description">${description}</desc>`);
  return svg.replace('</svg>', `<rect x="1" y="1" width="1198" height="${height - 2}" rx="16" fill="none" stroke="#263550" stroke-width="2"/></svg>`);
}

function roundedPanel(svg, id) {
  const [x, y, width, height] = svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
  // Crop the background and moving artwork too, not just the border. Read the
  // final viewport so mobile crops with a nonzero origin get the same corners.
  svg = svg.replace(/<rect x="1" y="1" width="1198" height="\d+" rx="16" fill="none" stroke="#263550" stroke-width="2"\/>/, '');
  svg = svg.replace('</defs>', `<clipPath id="${id}"><rect x="${x}" y="${y}" width="${width}" height="${height}" rx="16"/></clipPath></defs><g clip-path="url(#${id})">`);
  return svg.replace('</svg>', `</g><rect x="${x + 1}" y="${y + 1}" width="${width - 2}" height="${height - 2}" rx="16" fill="none" stroke="#263550" stroke-width="2"/></svg>`);
}

function fill(svg, data) {
  const known = new Set(svgFields(svg).map(f => f.token));
  const unused = Object.keys(data).filter(k => !known.has(k));
  const result = fillSvg(svg, data);
  const errors = [...slotProblems(result.svg), ...result.errors];
  if (unused.length || errors.length) throw new Error(JSON.stringify({ unused, errors }));
  return result.svg;
}

// SMIL cannot reliably be paused with CSS. Supply truly animation-free images
// through README <picture> media selection, instead of a cosmetic pause rule.
function still(svg) {
  return svg.replace(/<animateMotion\b[^>]*>[\s\S]*?<\/animateMotion>/g, '')
    .replace(/<animate(?:Transform|Motion)?\b[^>]*\/\s*>/g, '');
}

function write(name, svg) {
  const dest = join(root, 'assets', name);
  mkdirSync(dirname(dest), { recursive: true });
  writeFileSync(dest, svg.split('\n').map(line => line.trimEnd()).join('\n').trim() + '\n');
}

function variants(name, desktop, mobile) {
  write(`${name}.svg`, desktop);
  write(`mobile/${name}.svg`, mobile);
  write(`still/${name}.svg`, still(desktop));
  write(`still/mobile-${name}.svg`, still(mobile));
}

let hero = read('aurora-veil.svg');
hero = hero.replaceAll('#ff3d8a', '#A78BFA').replaceAll('#fcd34d', '#4FBCFF')
  .replaceAll('#f4d35e', '#4FBCFF').replaceAll('#070b22', '#080E1C');
// Preserve the original atmosphere, grain, mint highlights, and full sky.
// Only the name and palette are personalized; no toolbar overlays the aurora.
const typography = hero.indexOf('<!-- Type —');
hero = hero.slice(0, typography) + `
  <g font-family="Georgia, 'Times New Roman', serif" font-style="italic" font-weight="500" letter-spacing="-1.5">
    ${slot(80, 368, 74, 'name', 28, '#FEF3C7', 'filter="url(#av-glow)" opacity="0.35" aria-hidden="true"')}
    ${slot(80, 368, 74, 'name', 28, '#FEF3C7')}
  </g>
  <g font-family="${mono}">
    ${slot(82, 398, 12, 'tagline', 52, '#3FFFE6', 'letter-spacing="3" data-case="upper"')}
  </g></svg>`;
hero = hero.replace('</svg>', `<g font-family="Georgia, serif" font-style="italic">${slot(1120, 398, 16, 'coordinates', 36, '#CAD5E8', 'text-anchor="end"')}</g></svg>`);
hero = fill(frame(hero, 'Dang Hoang Huy | Software Developer', 'Animated cyan and violet aurora over the original mountain horizon. Software Engineering Student | Software Developer. Da Nang, Vietnam.'), values.hero);
// Round the actual artwork rather than drawing a rounded border over square corners.
hero = hero.replace('</defs>', '<clipPath id="av-canvas"><rect width="1200" height="420" rx="16"/></clipPath></defs><g clip-path="url(#av-canvas)">')
  .replace('<rect x="1" y="1" width=', '</g><rect x="1" y="1" width=');
let mobileHero = hero.replace('viewBox="0 0 1200 420" width="1200" height="420"', 'viewBox="0 0 600 420" width="600" height="420"');
mobileHero = mobileHero.replace('width="1198"', 'width="598"')
  .replace('<rect width="1200" height="420" rx="16"/>', '<rect width="600" height="420" rx="16"/>')
  .replaceAll('x="80" y="368" font-size="74"', 'x="32" y="316" font-size="60"');
mobileHero = mobileHero.replace(/<text[^>]*data-slot="tagline"[^>]*>[\s\S]*?<\/text>/,
  text(34, 352, 20, 'Software Engineering Student', '#3FFFE6') + text(34, 380, 20, 'Software Developer', '#3FFFE6'))
  .replace('x="1120" y="398"', 'x="34" y="405"')
  .replace('text-anchor="end"', 'text-anchor="start"');
variants('aurora-veil', hero, mobileHero);

let neural = read('neural-pulse-lattice.svg').replaceAll('#050810', '#080E1C')
  .replaceAll('#fef3c7', '#3FFFE6').replaceAll('#a5b4cf', '#CAD5E8')
  .replaceAll('#4ade80', '#3FFFE6');
const panel = neural.indexOf('<!-- Vertical separator -->');
// Preserve all ten original nodes, fifteen paths, and nine staggered signals.
// Slow the neural field so the aurora remains the primary effect.
neural = neural.slice(0, panel).replace(/dur="([\d.]+)s"/g, (_, n) => `dur="${Number(n) * 2}s"`);
const network = neural.indexOf('<!-- Background grid -->');
neural = neural.slice(0, network) + '<g opacity="0.8">' + neural.slice(network) + '</g>';
const nodeLabels = `<g font-family="${mono}" font-size="16" fill="#CAD5E8">
  ${text(102, 55, 16, 'NETWORKING', '#4FBCFF')}
  ${text(280, 260, 16, 'CONCURRENCY', '#A78BFA')}
  ${text(470, 70, 16, 'MOBILE', '#3FFFE6')}
  ${text(555, 355, 16, 'AI + MEDIA', '#A78BFA')}
  ${text(42, 342, 14, 'UNDERSTAND THE SYSTEM. BUILD WITH INTENTION.', '#CAD5E8')}
</g>`;
const profilePanel = (x, y, width) => `<g transform="translate(${x},${y})" font-family="${mono}">
  <rect x="0" y="0" width="${width}" height="300" rx="12" fill="#0D1628" stroke="#263550"/>
  ${text(24, 35, 14, '01 / ENGINEER PROFILE', '#3FFFE6', 'letter-spacing="2"')}
  <g font-family="${sans}">${slot(24, 80, 32, 'name', 20, '#EDF4FF', 'font-weight="650"')}</g>
  ${slot(24, 110, 15, 'role', 31, '#A78BFA')}
  <path d="M24 130H${width - 24}" stroke="#263550"/>
  ${['one', 'two', 'three', 'four', 'five'].map((n, i) =>
    slot(24, 158 + i * 28, 15, `stat_${n}_label`, 20, '#CAD5E8') +
    slot(width - 24, 158 + i * 28, 16, `stat_${n}_value`, 24, '#EDF4FF', 'text-anchor="end"')).join('')}
</g>`;
let neuralDesktop = fill(frame(neural + nodeLabels + profilePanel(714, 30, 450) + '</svg>',
  'Engineering lens - connected disciplines', 'Original neural paths connect networking, concurrency, mobile development, multimedia, and offline AI.', 360), values.profile);
neuralDesktop = neuralDesktop.replace('viewBox="0 0 1200 420" width="1200" height="420"', 'viewBox="0 0 1200 360" width="1200" height="360"');
// A separate viewport keeps real text readable on phones, without GitHub CSS.
let neuralMobile = neural.replace('viewBox="0 0 1200 420" width="1200" height="420"', 'viewBox="0 0 600 540" width="600" height="540"');
neuralMobile = neuralMobile.replace('<rect width="1200" height="420"', '<rect width="600" height="540"');
const mobileNetwork = neuralMobile.indexOf('<g opacity="0.8">');
neuralMobile = neuralMobile.slice(0, mobileNetwork) + '<g transform="translate(5,-10) scale(0.65)">' + neuralMobile.slice(mobileNetwork) + '</g>';
neuralMobile = fill(neuralMobile + profilePanel(24, 216, 552) + '</svg>', values.profile);
neuralMobile = neuralMobile.replace(/(<svg[^>]*>)/, `$1\n${sourceComment}<title>Engineering lens</title>`);
variants('neural-pulse-lattice', roundedPanel(neuralDesktop, 'np-canvas'), roundedPanel(neuralMobile, 'np-canvas'));

let sphere = read('tech-sphere.svg').replaceAll('#040614', '#080E1C')
  .replaceAll('#5cffd9', '#3FFFE6').replaceAll('#fef3c7', '#3FFFE6')
  .replaceAll('#a5b4cf', '#CAD5E8').replaceAll('#5a648b', '#CAD5E8');
const left = sphere.indexOf('<!-- Side panel — left -->');
const right = sphere.indexOf('<!-- Sphere — right -->');
const intro = `<g transform="translate(60,55)" font-family="${mono}">
  ${text(0, 0, 14, '02 / TECHNOLOGY ORBIT', '#3FFFE6', 'letter-spacing="2"')}
  <g font-family="${sans}">${slot(0, 58, 40, 'name', 20, '#EDF4FF', 'font-weight="650"')}</g>
  ${slot(0, 91, 16, 'role', 37, '#A78BFA')}
  <path d="M0 115H420" stroke="#263550"/>
  ${['one', 'two', 'three', 'four'].map((n, i) => slot(0, 149 + i * 26, 16, `bio_line_${n}`, 55, '#CAD5E8')).join('')}
  ${text(0, 278, 12, 'PROGRAMMING LANGUAGES', '#CAD5E8')}${slot(188, 278, 15, 'ring_outer', 34, '#3FFFE6')}
  ${text(0, 306, 14, 'PLATFORMS', '#CAD5E8')}${slot(188, 306, 15, 'ring_middle', 34, '#4FBCFF')}
  ${text(0, 334, 14, 'DATA + TOOLS', '#CAD5E8')}${slot(188, 334, 15, 'ring_inner', 34, '#A78BFA')}
</g><path d="M540 36V384" stroke="#263550"/>`;
sphere = sphere.slice(0, left) + intro + sphere.slice(right);
sphere = sphere.replaceAll('dur="22s"', 'dur="44s"');
const tokensBegin = sphere.indexOf('<!-- Tech tokens');
const tokensEnd = sphere.indexOf('<!-- Center node -->');
const techs = [
  ['orbit_outer_one', -140, -65, '#3FFFE6'], ['orbit_outer_two', -55, -143, '#3FFFE6'],
  ['orbit_outer_three', 76, -128, '#3FFFE6'], ['orbit_middle_one', 148, -35, '#4FBCFF'],
  ['orbit_middle_two', 135, 80, '#4FBCFF'], ['orbit_inner_one', 30, 148, '#A78BFA'],
  ['orbit_inner_two', -98, 125, '#A78BFA'], ['orbit_inner_three', -152, 35, '#A78BFA']
];
// The original sibling rotations turn the labels too. Counter-rotate each
// capsule locally as well so every technology stays upright throughout a cycle.
const tokenMarkup = `<g font-family="${mono}" font-size="18" font-weight="500">
  <animateTransform attributeName="transform" type="rotate" from="0" to="-360" dur="44s" repeatCount="indefinite"/>
  ${techs.map(([token, x, y, color]) => `<g transform="translate(${x},${y})"><g>
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="44s" repeatCount="indefinite"/>
    <rect x="-56" y="-18" width="112" height="36" rx="18" fill="#0D1628" stroke="${color}" stroke-opacity="0.45"/>
    ${slot(0, 6, 18, token, 9, color, 'text-anchor="middle"')}
  </g></g>`).join('')}
</g>`;
sphere = sphere.slice(0, tokensBegin) + tokenMarkup + sphere.slice(tokensEnd);
sphere = sphere.slice(0, sphere.indexOf('<!-- Bottom register -->')) + '</svg>';
sphere = fill(frame(sphere, 'Technology orbit - eight tools, connected disciplines',
  'Java, Dart, Python, Flutter, Android, MySQL, Firebase, and Git. Original shaded sphere and rotating wireframe. Rings group domains, with no proficiency or tenure ranking.'), values.orbit);
let sphereMobile = sphere.replace('viewBox="0 0 1200 420" width="1200" height="420"', 'viewBox="600 0 480 420" width="480" height="420"');
sphereMobile = sphereMobile.replace(/<rect x="1" y="1"[^>]*\/>/, '');
const compactSphere = sphere.replace('viewBox="0 0 1200 420" width="1200" height="420"', 'viewBox="0 0 1200 400" width="1200" height="400"')
  .replace('width="1198" height="418"', 'width="1198" height="398"');
variants('tech-sphere', roundedPanel(compactSphere, 'ts-canvas'), roundedPanel(sphereMobile, 'ts-canvas'));

// Static mission panels echo the neural paths and orbital geometry. Project
// names, contributions, and links live in the surrounding accessible HTML.
for (const [number, name, label, shape] of [
  ['01', 'storage', 'NETWORK SYSTEMS', '<ellipse cx="1070" cy="30" rx="38" ry="12"/><path d="M1032 30v38c0 16 76 16 76 0V30M1032 49c0 16 76 16 76 0"/>'],
  ['02', 'recorder', 'MOBILE + MULTIMEDIA', '<circle cx="1070" cy="48" r="30"/><path d="m1062 33 23 15-23 15ZM996 48h24m100 0h24"/>'],
  ['03', 'vnc', 'REMOTE CONNECTIVITY', '<rect x="1024" y="24" width="62" height="42" rx="4"/><rect x="1090" y="40" width="22" height="36" rx="3"/><path d="M1044 76h24m-12-10v10M1082 36l12-8"/>'],
  ['04', 'news', 'BACKEND PIPELINES', '<rect x="1008" y="30" width="30" height="36" rx="4"/><rect x="1060" y="30" width="30" height="36" rx="4"/><path d="M1038 48h22m30 0h26m-9-7 9 7-9 7"/>']
]) {
  write(`mission-${name}.svg`, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 96" width="1200" height="96" role="img" aria-label="Mission ${number}: ${label.toLowerCase()}">
    <rect x="1" y="1" width="1198" height="94" rx="12" fill="#080E1C" stroke="#263550" stroke-width="2"/>
    <circle cx="62" cy="48" r="27" fill="none" stroke="#3FFFE6" stroke-opacity="0.35"/>
    <g font-family="${mono}">${text(62, 58, 28, number, '#3FFFE6', 'text-anchor="middle"')}${text(116, 57, 25, label, '#CAD5E8', 'letter-spacing="3"')}</g>
    <path d="M700 48h160l40-20 48 40h40" fill="none" stroke="#263550"/>
    <g fill="none" stroke="#A78BFA" stroke-width="2">${shape}</g>
  </svg>`);
}
console.log('Built 3 adapted template families (desktop, mobile, reduced motion) and 4 mission panels.');
