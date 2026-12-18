# Dynamic 3D imaging with color-coded structured light

Shenzhen University · Undergraduate project, 2016 · [中文](README.md)

A camera captures projected stripes as a ball falls. Each three-stripe neighborhood identifies a position in the projected pattern. Calibration relates image coordinates to surface height.

## How it works\n\n![Projected stripes, camera view and estimated height](modern/principle.gif)\n\nIllustration only. Follow the ball from left to right across the three synchronized views. Calibration converts stripe displacement relative to a flat reference into height.\n\n## Experimental replay

| 2016 · Original surface | 2026-12-18 · Relative brightness |
|---|---|
| ![Original](modern/motion.gif) | ![New rendering](modern/relative.gif) |

The right panel renders intensity from archived overhead images. It has no metric depth scale. A separate test on eight held-out board heights gave a mean absolute Z error of **0.349 mm**. [Validation notes (Chinese)](modern/results.md)

[Download the standalone viewer](https://github.com/JlFernandes/Dynamic-three-dimensional-imaging-technology/raw/refs/heads/master/modern/viewer.html) and open it locally. Select the second tab to rotate and zoom a separate 531-point toy scan.

The thesis reports 500 fps acquisition followed by offline processing. This replay uses 90 archived surface renders at 80 ms per frame, approximately four times slower than the recorded motion. The original high-speed camera sequence and full batch pipeline are unavailable here.

From the repository root, install NumPy, SciPy and Pillow with Python 3.12, then run `python modern/replay.py` to validate the codebook, check one calibration example and rebuild both previews. The [source guide](modern/guide.md) maps the original MATLAB experiments to their roles.
