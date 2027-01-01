# Profile maintenance

Run these commands from the repository root with Python 3.11 or newer.

| Command | Result |
| --- | --- |
| `python tools/profile_banner.py` | Render the two Han River banners for the current time in Vietnam. |
| `python tools/river_lights.py` | Fetch the public GitHub contribution calendar and write `dist/river-lights.svg`. |
| `python tools/preview.py` | Build `docs/preview.html` with offline previews for every season and time of day. |
| `python tools/test_profile_banner.py` | Check the calendar, poses, flag and day phases. |
| `python tools/validate.py` | Check the README, SVG references and workflows. |

Install `markdown-it-py` for the preview and Markdown checks, `PyYAML` for workflow checks and `tzdata` if Python lacks the Vietnam time zone. The preview uses the last fetched `origin/output` graph or a [sample calendar](calendar-sample.json).

## Artwork

Edit the [icons](../assets/pixels/) directly as SVG. The [pixel layers](art/) each start with a palette. A blank line separates layers. Each header gives the layer name and its x and y offsets. One character represents one pixel. A dot leaves the pixel unchanged and a dash clears it. Keep transparent padding on hats to preserve the anchor. [The renderer](river.py) adds holiday effects, movement and the time-of-day palette.

The [calendar](holidays.json) uses date ranges from [my portfolio](https://github.com/justinbiahoi05/portfolio/tree/63d76bccdc1fa5c2e955d8623e29c79b19dbe644/src) under its [MIT license](../licenses/portfolio-MIT.txt). Annual ranges repeat. Extend the Tết and Mid-Autumn windows before 2037. Lunar events take priority.
