# RGBA frame comparison can hide SVG animation

Status: **VERIFIED** during the Cosmic Engineer profile implementation.

Boundary: local browser screenshot harness, Windows, Python 3.11, Playwright
1.65.3, installed Chromium/Chrome. This is not a defect in the SVG assets.

Symptom: all three SMIL assets appeared stationary to a pixel comparison,
although the browser selected their animated sources and the SVG clock and
transformation matrices advanced normally.

Fastest diagnostic: compare the same two screenshot frames with
`ImageChops.difference(a, b).getbbox()` in RGBA and then in RGB. The observed
RGBA result was `None`; the RGB result was `(495, 34, 830, 302)` for the orbit.
The frame bytes also differed.

Confirmed cause: both frames have identical opaque alpha channels. The RGBA
bounding-box calculation can use the empty difference in the alpha band,
hiding changes in visible RGB channels.

Verified fix: convert both screenshots to RGB before computing a difference.
The maintained capture tool compares clipped page screenshots of actual
embedded `<img>` elements, then repeats the check with reduced motion enabled.
Animated assets must change; reduced-motion variants must remain identical.
Evidence: `docs/animation-validation.json` and `docs/visual-validation.json`.

Failed approach: treating an empty RGBA difference bounding box as proof that
SMIL did not run. Do not rewrite the artwork or change browser versions based
on that result alone. This lesson applies to visible-pixel comparisons of
RGBA screenshots; it does not establish anything about GitHub's image proxy
or browsers other than the recorded local environment.
