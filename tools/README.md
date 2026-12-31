# Tools

`pip install -r tools/requirements.txt`, then run any of them with `--help`.

| Script | Does |
|---|---|
| `check_print.py` | Slices an STL and reports floating material, overhangs, thin walls, bed fit, clearances and hole sizes. Defaults suit a 256 mm bed and a 0.4 mm nozzle. It doesn't judge warping, cooling or strength. |
| `match_camera.py` | Finds where a photo was taken from, then draws the model over it. See [finding sizes](../guide/measuring.md#matching-the-camera-to-a-photo). |
| `check_contribution.py` | Looks through your changes for private details, oversized files and a README that wasn't updated. Run it before a pull request. |
