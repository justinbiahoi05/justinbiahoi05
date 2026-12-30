# Profile banners

The [desktop](./assets/han-river.svg) and [mobile](./assets/mobile/han-river.svg) scenes show Dragon Bridge in the morning (05:00), afternoon (12:00) and at night (18:00), in Vietnam time. Decorations change with the Vietnamese holiday calendar. Motion is enabled only when the viewer allows it.

The gallery below preserves the previous portfolio illustrations and shows the dates used by the new pixel art. Both endpoints follow Vietnam time. Tết takes priority over Valentine’s Day.

## New Year

December 29 through January 3 · [Mobile](./assets/holidays/mobile-new-year.svg) · [Still](./assets/holidays/still/new-year.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-new-year.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/new-year.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-new-year.svg">
  <img src="./assets/holidays/new-year.svg" width="100%" alt="New Year · Dang Hoang Huy">
</picture>

## Tết · Lunar New Year

Seven days before Tết through the seventh day of the lunar year · [Mobile](./assets/holidays/mobile-tet.svg) · [Still](./assets/holidays/still/tet.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-tet.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/tet.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-tet.svg">
  <img src="./assets/holidays/tet.svg" width="100%" alt="Tết · Lunar New Year · Dang Hoang Huy">
</picture>

## Valentine’s Day

February 13-14 · [Mobile](./assets/holidays/mobile-valentine.svg) · [Still](./assets/holidays/still/valentine.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-valentine.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/valentine.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-valentine.svg">
  <img src="./assets/holidays/valentine.svg" width="100%" alt="Valentine’s Day · Dang Hoang Huy">
</picture>

## Reunification Day and Labour Day

April 30 through May 1 · [Mobile](./assets/holidays/mobile-reunification.svg) · [Still](./assets/holidays/still/reunification.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-reunification.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/reunification.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-reunification.svg">
  <img src="./assets/holidays/reunification.svg" width="100%" alt="Reunification Day and Labour Day · Dang Hoang Huy">
</picture>

## Vietnam’s National Day

September 1-2 · [Mobile](./assets/holidays/mobile-national-day.svg) · [Still](./assets/holidays/still/national-day.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-national-day.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/national-day.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-national-day.svg">
  <img src="./assets/holidays/national-day.svg" width="100%" alt="Vietnam’s National Day · Dang Hoang Huy">
</picture>

## Mid-Autumn Festival

Three days before the festival through the festival evening · [Mobile](./assets/holidays/mobile-mid-autumn.svg) · [Still](./assets/holidays/still/mid-autumn.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-mid-autumn.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/mid-autumn.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-mid-autumn.svg">
  <img src="./assets/holidays/mid-autumn.svg" width="100%" alt="Mid-Autumn Festival · Dang Hoang Huy">
</picture>

## Halloween

October 28-31 · [Mobile](./assets/holidays/mobile-halloween.svg) · [Still](./assets/holidays/still/halloween.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-halloween.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/halloween.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-halloween.svg">
  <img src="./assets/holidays/halloween.svg" width="100%" alt="Halloween · Dang Hoang Huy">
</picture>

## Christmas

December 20-26 · [Mobile](./assets/holidays/mobile-christmas.svg) · [Still](./assets/holidays/still/christmas.svg)

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/holidays/still/mobile-christmas.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/holidays/still/christmas.svg">
  <source media="(max-width: 600px)" srcset="./assets/holidays/mobile-christmas.svg">
  <img src="./assets/holidays/christmas.svg" width="100%" alt="Christmas · Dang Hoang Huy">
</picture>

## How it works

[Seasonal profile banner](./.github/workflows/profile-banner.yml) checks for changes at 00:03, 05:03, 12:03 and 18:03 in Vietnam. A second check follows each transition 84 minutes later. GitHub may queue runs or cache the previous image. Use **Run workflow** on master to check the actual date manually. The job renders the two river images with [river.py](./tools/river.py) and updates the year in the four New Year gallery images. It skips commits when nothing changes. The README always uses the same two image paths.

Run `python3 tools/preview.py` with markdown-it-py installed to build the offline preview. Choose the time and holiday independently in `docs/preview.html`. The HTML uses the latest locally fetched river lights graph or a saved public calendar from 31 December 2026.

Run `python3 tools/test_profile_banner.py` to check switching without modifying the profile. Run `python3 tools/profile_banner.py` to apply today's selection locally.

The [illustrations and calendar](https://github.com/justinbiahoi05/portfolio/tree/63d76bccdc1fa5c2e955d8623e29c79b19dbe644/src) come from my portfolio under its [MIT license](./licenses/portfolio-MIT.txt). The profile includes its own assets so the daily job needs no external calendar or rendering service.

To refresh the archived portfolio illustrations and dates, use Node 24 with a trusted local portfolio checkout and its dependencies installed. Run `node tools/build-holidays.mjs ../portfolio 2027` from this repository, replacing the last argument with the target New Year. The scheduled job updates the year during each New Year window. Extend [the lunar dates](https://github.com/justinbiahoi05/portfolio/blob/main/docs/seasonal-experience.md) in the portfolio before 2037 and regenerate. Gregorian holidays recur automatically.
