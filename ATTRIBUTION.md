# Profile artwork and sources

## Han River and pixel icons

The [banner generator](./tools/river.py) draws Dragon Bridge, the riverside and the cat. The cat’s reaction is a pixel interpretation of a reference photo. Run `python tools/profile_banner.py` to render the scene for the current date and time in Vietnam. Run `python tools/icons.py` to regenerate the [pixel icons](./assets/pixels/).

The holiday dates and [archived seasonal illustrations](./BANNERS.md) come from [my portfolio](https://github.com/justinbiahoi05/portfolio/tree/63d76bccdc1fa5c2e955d8623e29c79b19dbe644/src). The [portfolio MIT license](./licenses/portfolio-MIT.txt) is included here.

## River lights

[River lights](./tools/river_lights.py) reads the public [GitHub calendar](https://github.com/users/justinbiahoi05/contributions) directly. The illustration uses GitHub's five daily activity levels. Each week starts on Sunday. The [offline sample](./tools/calendar-sample.json) contains the public levels from 1 January through 31 December 2026.

The [workflow](./.github/workflows/river-lights.yml) uses [actions/checkout](https://github.com/actions/checkout) and [crazy-max/ghaction-github-pages](https://github.com/crazy-max/ghaction-github-pages) to publish the generated SVG to the output branch. The GitHub token is only used by the checkout and publication steps.
