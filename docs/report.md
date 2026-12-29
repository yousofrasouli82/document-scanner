# Document scanning with perspective correction

[Project overview](../README.md) · [Undergraduate files](../original-version/)

## How I turned four corners into a page

I wrote this undergraduate vision project to turn a photograph of a page into a front-facing image. The part I wanted to understand was how four unordered points determine the shape of the output.

I converted the image to grayscale, applied a Gaussian blur and used Canny edges to locate boundaries. My selection rule examines contours in descending area order and takes the first polygon with four vertices. I kept windows for the edges, contours and chosen corners so I could see where the pipeline failed.

## The geometry I implemented

OpenCV returns corners in contour order. I used coordinate sums and differences to label the top-left, top-right, bottom-right and bottom-left points. I then measured both horizontal edges and used the longer one for the width. I repeated that calculation for the height. Those dimensions define the four target coordinates I pass to OpenCV’s perspective transform.

For example, horizontal edges of 410 and 445 pixels give a destination width of 445 pixels. The right edge is at x = 444 because indexing starts at zero. This is a worked example of the rule in the source.

## Two enhancement paths

I used histogram equalization and denoising for the grayscale image. For color, I denoised the image and applied CLAHE to the lightness channel in LAB space. Keeping the two paths separate let me compare text contrast with the appearance of the original page.

## Tracing a corner through the transform

| Position | Rule in `order_points` | Destination |
| --- | --- | --- |
| Top left | Minimum x + y | (0, 0) |
| Top right | Minimum y − x | (width − 1, 0) |
| Bottom right | Maximum x + y | (width − 1, height − 1) |
| Bottom left | Maximum y − x | (0, height − 1) |

The order of these rows also determines which source point is paired with each target point. A swapped pair can mirror or twist the page even when all four corners were detected correctly.

## Follow the implementation

| What to inspect | Source |
| --- | --- |
| Edges and ranked contours | [`گرافیک 1.py` · 4–26](../original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L4-L26) |
| Selecting and ordering the corners | [`گرافیک 1.py` · 27–49](../original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L27-L49) |
| Output dimensions and homography | [`گرافیک 1.py` · 50–70](../original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L50-L70) |
| Gray and color enhancement | [`گرافیک 1.py` · 71–91](../original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L71-L91) |

## What I would revisit

A large rectangular background can be selected before the page. A symmetric diamond can also give tied sums or differences, so corner ordering deserves a separate test. I retained both decisions as written.

I have preserved this behavior in the source so that a reader can review the decisions I made during my degree. The archive keeps the original logic, naming and comments.

## Execution context

Python, NumPy and a desktop build of opencv-python. The script opens interactive windows and reads an absolute image path. In a working copy, select a photo you own and use a separate output directory for the two JPEGs. The input photo is excluded.

## Later work

The [separate demonstration](../edited-version/README.md) was developed after the coursework. Its [measurements and tests](../edited-version/docs/report.md) describe that revision only.
