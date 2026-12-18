# Dynamic 3D imaging with color-coded structured light

Shenzhen University · Undergraduate project, 2016 · [中文](README.md)

A camera captures projected stripes as a ball falls. Each three-stripe neighborhood identifies a position in the projected pattern. Calibration relates image coordinates to surface height.

![Reconstructed motion](modern/motion.gif)

[Download the standalone viewer](https://github.com/JlFernandes/Dynamic-three-dimensional-imaging-technology/raw/refs/heads/master/modern/viewer.html) and open it locally. Select the second tab to rotate and zoom a separate 531-point toy scan.

The thesis reports 500 fps acquisition followed by offline processing. This replay uses 90 archived surface renders at 80 ms per frame, approximately four times slower than the recorded motion. The original high-speed camera sequence and full batch pipeline are unavailable here.

From the repository root, install NumPy, SciPy and Pillow with Python 3.12, then run `python modern/replay.py` to validate the codebook, check one calibration example and rebuild both previews. The [source guide](modern/guide.md) maps the original MATLAB experiments to their roles.
