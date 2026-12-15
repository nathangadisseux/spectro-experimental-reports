# Spectroscopic experimental reports

Interactive reports for six experimental tests. Open the published site:

https://nathangadisseux.github.io/spectro-experimental-reports/#Test_1

No Python installation or manual download is needed. The site includes a test
selector, time navigation/playback, spectra and calibration controls, spectral
references, telemetry, synchronized camera previews and CSV export.

## Data and processing

- All spectral samples and acquisition timestamps in the generated viewers are retained.
- Graphite K is used for tests 1/4/5/6; Cork K for tests 2/3.
- K is capped at 1e-3 before Gaussian smoothing of log(K), sigma=5 nm rising smoothly to 30 nm near the cap.
- F is clamped to at least 1 before Gaussian smoothing, sigma=20 nm, across the full grid.
- The product K × F receives additional Gaussian smoothing, sigma=10 nm, before calibration of the measured signal.
- Camera images are the exact existing JPEG previews, not full-resolution TIFF originals.

## Time reference

All viewer times are seconds since the test's configured plasma activation
(t=0). Pre-plasma data are shown with negative times. CSV exports retain the
original acquisition clocks as additional traceability fields. No timestamps,
samples or synchronization offsets are altered by this display convention.

## Calibration controls

The INT viewer has separate K and F controls. K is enabled by default for all tests.
F is enabled by default for tests 1–3 and disabled for tests 4–6. F requires K.
K-only uses the saved smoothed K; K + F retains the existing smoothed total
coefficient. CSV exports follow the selected corrections and record K_applied
and F_applied.

In Test 5, the early interval is labelled “Vérification laser” and is not a
probe injection. The sole real probe injection is labelled “Cycle 1”.
