# Artwork and credits

The river scene, lettering, cat and project icons are original pixel art for this profile. Run `python tools/profile_banner.py` to render today's [seasonal banner](./BANNERS.md) and `python tools/icons.py` to redraw the icons. The calendar comes from [the portfolio](./licenses/portfolio-MIT.txt).

## Earlier templates and contribution graph

The previous design combined the original **Aurora Veil**, **Neural Pulse Lattice**,
**Tech Sphere**, and **Pac-Man Graph** templates from
[Awesome GitHub Profile](https://github.com/beydemirfurkan/awesome-github-profile),
reviewed at commit [`b065d891d661cdaacff4e6a0be643199698931c1`](https://github.com/beydemirfurkan/awesome-github-profile/tree/b065d891d661cdaacff4e6a0be643199698931c1).

Copyright (c) 2026 Awesome GitHub Profile contributors.
The complete repository MIT license is retained in
[licenses/awesome-github-profile-MIT.txt](./licenses/awesome-github-profile-MIT.txt).
Individual template credits also describe their original compositions as CC0;
this adaptation conservatively preserves the repository's MIT notice.

The unchanged original SVGs and official `scripts/fill-core.mjs` live in
`tools/vendor/`. The upstream CLI, schema, fill implementation, metadata,
template documentation, and Pac-Man workflow were inspected before use.
The four official `schema` commands were run against the reviewed sources.
`tools/build-assets.mjs` uses the original `fillSvg`, `svgFields`, and
`slotProblems` functions to validate and fill the customized layouts. No remote
installer or `npx github:…` command was executed.

The aurora retains the original three displacement filters, seed timing,
layering, stars, and mountain ridge. The lattice retains its ten nodes,
fifteen paths, and nine signal trajectories. The sphere retains its shading,
wireframe, rim, and orbital mechanism, with local counter-rotation to keep
labels upright. Colors, typography, information hierarchy, and panel layouts
were adapted for this profile. Ring distance no longer represents tenure.
Mobile and reduced-motion variants are generated from those same sources.

The native `<picture>` theme selection and `<details>/<summary>` mission
disclosures also follow the original **Light / Dark Switcher** and
**Collapsible Projects** templates from the same reviewed revision:
[Light / Dark Switcher](https://github.com/beydemirfurkan/awesome-github-profile/tree/b065d891d661cdaacff4e6a0be643199698931c1/templates/08-markdown-tricks/light-dark-switcher),
[Collapsible Projects](https://github.com/beydemirfurkan/awesome-github-profile/tree/b065d891d661cdaacff4e6a0be643199698931c1/templates/08-markdown-tricks/collapsible-projects).
The Aurora Veil header is followed by a short introduction and contact links.
The ten project illustrations in `tools/project-banners.mjs` are original SVG
artwork. Each one has an animated version and a matching still in `assets/still/`.
No sample employer, writing activity, journal quotation, or social handle is used.

## River lights

[River lights](./tools/river_lights.py) reads the public [GitHub calendar](https://github.com/users/justinbiahoi05/contributions) directly. The illustration uses GitHub's five daily activity levels. Each week starts on Sunday. The [offline sample](./tools/calendar-sample.json) contains the public levels from 1 January through 31 December 2026.

The [workflow](./.github/workflows/river-lights.yml) uses [actions/checkout](https://github.com/actions/checkout) and [crazy-max/ghaction-github-pages](https://github.com/crazy-max/ghaction-github-pages) to publish the generated SVG to the output branch. It replaces the earlier Pac-Man graph workflow. The GitHub token is only used by the checkout and publication steps.
