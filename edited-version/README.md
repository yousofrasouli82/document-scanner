> **Later adaptation.** This page describes a later, AI-assisted adaptation. Its results apply only to that version. [Read the undergraduate source](../original-version/).

# Document perspective correction

Can a tilted page be recovered without a manual crop?

Gaussian blur and Canny edges produce contours.

## Main finding

The generated 600 × 450 scene produced a 510 × 343 rectified page. The test checks corner ordering and the empty-contour case.

![Synthetic scanner output](docs/scan.png)

## Run locally

Use Python 3.12 from the repository root. These commands use PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py
```

On Linux or macOS, use `.venv/bin/python` as the interpreter after creating the environment. Use the environment interpreter for all additional commands.

Inspect `outputs/example.png`, `outputs/gray.png` and `outputs/color.png`. To scan your own picture, run `python main.py --input data/page.jpg`.

## Interpretation

A larger quadrilateral can be mistaken for the page. Shadows, blur and curled paper need separate evaluation. This example tests geometry on a generated page.

[Read the technical report](docs/report.md) · [Inspect the implementation](main.py) · [Review the test](test_main.py)
