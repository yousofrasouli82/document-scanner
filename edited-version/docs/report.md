> **Later adaptation.** This page describes a later, AI-assisted adaptation. Its results apply only to that version. [Read the undergraduate source](../../original-version/).

# Document perspective correction · experiment report

## Question

Can a tilted page be recovered without a manual crop?

## Method

Gaussian blur and Canny edges produce contours. The first four-corner approximation in descending area order supplies the corners for a perspective warp. Separate branches enhance grayscale and color contrast.

## Observations

The generated 600 × 450 scene produced a 510 × 343 rectified page. The test checks corner ordering and the empty-contour case.

## Example output

![Color-corrected synthetic page](scan.png)

## Limits

A larger quadrilateral can be mistaken for the page. Shadows, blur and curled paper need separate evaluation. This example tests geometry on a generated page.

## Reproduce

Inspect `outputs/example.png`, `outputs/gray.png` and `outputs/color.png`. To scan your own picture, run `python main.py --input data/page.jpg`.

[Setup and test commands](../README.md)
