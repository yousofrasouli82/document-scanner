import cv2
import numpy as np


def preprocess_image(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print("Unable to load image")
        return (None, None)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)

    return (edges, image)


def find_contours(edges):
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)
    contour_image = np.zeros_like(edges)
    cv2.drawContours(contour_image, contours, -1, (255, 255, 255), 1)

    return contours


def get_document_corners(contours, image):
    for contour in contours:
        epsilon = 0.05 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        if len(approx) == 4:
            corner_image = image.copy()
            cv2.drawContours(corner_image, [approx], -1, (0, 255, 0), 2)

            return approx.reshape(4, 2)
    return None


def order_points(pts):
    rect = np.zeros((4, 2), dtype="float32")
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]
    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    return rect


def get_perspective_transform(corners, image):
    rect = order_points(corners)
    tl, tr, br, bl = rect
    widthA = np.sqrt((br[0] - bl[0]) ** 2 + (br[1] - bl[1]) ** 2)
    widthB = np.sqrt((tr[0] - tl[0]) ** 2 + (tr[1] - tl[1]) ** 2)
    maxWidth = max(int(widthA), int(widthB))
    heightA = np.sqrt((tr[0] - br[0]) ** 2 + (tr[1] - br[1]) ** 2)
    heightB = np.sqrt((tl[0] - bl[0]) ** 2 + (tl[1] - bl[1]) ** 2)
    maxHeight = max(int(heightA), int(heightB))
    dst = np.array(
        [[0, 0], [maxWidth - 1, 0], [maxWidth - 1, maxHeight - 1], [0, maxHeight - 1]],
        dtype="float32",
    )
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))

    return warped


def enhance_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    denoised = cv2.fastNlMeansDenoising(equalized, None, 30, 7, 21)

    return denoised


def enhance_color_image(image):
    contrast_enhanced = cv2.convertScaleAbs(image, alpha=1.0, beta=0)
    denoised_color = cv2.fastNlMeansDenoisingColored(
        contrast_enhanced, None, 10, 10, 7, 21
    )
    lab = cv2.cvtColor(denoised_color, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(l)
    lab = cv2.merge((l, a, b))
    equalized = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    return equalized


def main():
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser()
    parser.add_argument("--input")
    args = parser.parse_args()
    Path("outputs").mkdir(exist_ok=True)
    if not args.input:
        img = np.zeros((450, 600, 3), np.uint8)
        cv2.fillConvexPoly(
            img, np.array([[90, 50], [500, 85], [550, 410], [40, 390]]), (245, 245, 245)
        )
        cv2.putText(
            img, "SCAN  01", (130, 165), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (40, 60, 80), 3
        )
        for y in range(220, 350, 30):
            cv2.line(img, (125, y), (445, y + 8), (100, 100, 100), 3)
        cv2.imwrite("outputs/example.png", img)
    edges, img = preprocess_image(args.input or "outputs/example.png")
    if img is None:
        raise ValueError("Image unavailable.")
    corners = get_document_corners(find_contours(edges), img)
    if corners is None:
        raise ValueError("No page detected.")
    warp = get_perspective_transform(corners, img)
    print("Rectified dimensions:", warp.shape)
    for label, fn in [("gray", enhance_image), ("color", enhance_color_image)]:
        if not cv2.imwrite(f"outputs/{label}.png", fn(warp)):
            raise OSError(label)


if __name__ == "__main__":
    main()
