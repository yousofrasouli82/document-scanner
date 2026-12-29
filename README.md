# Document scanning with perspective correction

**Undergraduate coursework** · [Original source](original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py) · [All original files](original-version/) · [Technical report](docs/report.md)

I wrote this undergraduate vision project to turn a photograph of a page into a front-facing image. The part I wanted to understand was how four unordered points determine the shape of the output.

I am publishing the code I wrote during my degree to show how I approached the problem, implemented the steps by hand and reasoned about the results. The report follows my corner-ordering and sizing logic through to the OpenCV warp.

## A guided reading

| What to inspect | Source |
| --- | --- |
| Edges and ranked contours | [`گرافیک 1.py` · 4–26](original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L4-L26) |
| Selecting and ordering the corners | [`گرافیک 1.py` · 27–49](original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L27-L49) |
| Output dimensions and homography | [`گرافیک 1.py` · 50–70](original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L50-L70) |
| Gray and color enhancement | [`گرافیک 1.py` · 71–91](original-version/%DA%AF%D8%B1%D8%A7%D9%81%DB%8C%DA%A9%201.py#L71-L91) |

## Working with the original

Python, NumPy and a desktop build of opencv-python. The script opens interactive windows and reads an absolute image path. In a working copy, select a photo you own and use a separate output directory for the two JPEGs. The input photo is excluded.

## Version history

The [later adaptation](edited-version/README.md) has its own code, tests and [experiment report](edited-version/docs/report.md). CI checks the original files for integrity and syntax. The execution tests run only on the later adaptation.

The GitHub dates reflect publication and review. [File checksums](docs/source-sha256.txt) identify the archived source.
