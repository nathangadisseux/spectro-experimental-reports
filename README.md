# Spectroscopic experimental reports

Interactive reports for six experimental tests. Open the published site:

https://nathangadisseux.github.io/spectro-experimental-reports/#Test_1

No Python installation or manual download is needed. The site includes a test
selector, time navigation/playback, spectra and calibration controls, spectral
references, telemetry, synchronized camera previews and CSV export.

## Data and processing

- All spectral samples and acquisition timestamps in the generated viewers are retained.
- Graphite K is used for tests 1/4/5/6; Cork K for tests 2/3.
- K is capped at 1e-3 before Gaussian smoothing of log(K), sigma=5 nm.
- F is clamped to at least 1 before Gaussian smoothing, sigma=20 nm, across the full grid.
- F uses background-subtracted Phone means for tests 1/2/3 and unsubtracted means for 4/5/6.
- The product K × F receives additional Gaussian smoothing, sigma=10 nm, before calibration of the measured signal.
- Camera images are the exact existing JPEG previews, not full-resolution TIFF originals.

These are processed research reports, not a claim that weak-signal calibration
regions are physically reliable. In particular, test 1 has a large F in the
far infrared; imposed limits and smoothing do not increase measurement SNR.

## Notion

Paste the site URL into Notion and choose **Embed** if the client permits it,
or use a normal link to open the full-size report in a browser. Embedding still
needs testing in the actual Notion workspace; a working public URL does not
establish every Notion sandbox/browser combination works. If CSV downloads are
blocked by an iframe, open the report in a separate browser tab.

## Publishing

This is a dedicated publication repository: `site/` contains only generated HTML
and referenced JPEG previews. Raw TIFFs, Python environments and local project
folders are excluded. Content is public. Do not put credentials in this repository.

In repository Settings → Pages, select **GitHub Actions**. Run the
**Publish experimental reports to GitHub Pages** workflow. It validates every
report and preview before deploying. Only `site/` is published.

The local analysis project automatically updates its staging folder
`outputs/github-pages/` whenever `build_test_viewer.py` regenerates a test.
Synchronize the changed `site/` files into this repository, commit/push, then
run the deployment workflow again (or run `python3 publish_reports.py` from the local
analysis project to stage, verify, commit, push and deploy in one explicit command). Each deployment is a reproducible snapshot;
per-test manifests record source HTML hashes and sample counts.

No third-party plotting libraries, fonts or CDN dependencies are used.
All numerical processing and display run in the reader's browser.
