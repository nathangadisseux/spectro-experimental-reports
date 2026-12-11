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
- The product K × F receives additional Gaussian smoothing, sigma=10 nm, before calibration of the measured signal.
- Camera images are the exact existing JPEG previews, not full-resolution TIFF originals.
  
