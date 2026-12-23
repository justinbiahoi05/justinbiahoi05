# Template credits and provenance

The profile combines the original **Aurora Veil**, **Neural Pulse Lattice**,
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

Pac-Man Graph uses the official workflow's generation/publication design,
updated for `master` and the current generator contract. The gallery's arcade
illustration and sample activity counts are not used as contribution data.

GitHub Actions fetches these external actions at immutable reviewed commits:

| Action | Commit | Purpose |
| --- | --- | --- |
| [abozanona/pacman-contribution-graph](https://github.com/abozanona/pacman-contribution-graph) | `70945878b1118303b37b88060fc7145e1a57d7b1` | Fetch real GitHub contribution data; generate both themes |
| [crazy-max/ghaction-github-pages](https://github.com/crazy-max/ghaction-github-pages) | `df5cc2bfa78282ded844b354faee141f06b41865` (`v4`) | Publish `dist/` to the `output` branch, preserving history |

Upstream credits describe both actions as MIT. Their implementations are not
vendored here. The generator's reviewed wrapper sends the public username and
game statistics to its author's analytics/leaderboard service; it exposes no
opt-out input at this revision. The workflow passes only the built-in
`GITHUB_TOKEN`; no PAT or additional secret is required. The publisher is a
branch publisher; this workflow does not enable GitHub Pages hosting.
