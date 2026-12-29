import cv2
import numpy as np

def preprocess_image(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print('Unable to load image')
        return None, None
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    cv2.imshow("Preprocessed Image - Edges", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return edges, image

def find_contours(edges):
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)
    contour_image = np.zeros_like(edges)
    cv2.drawContours(contour_image, contours, -1, (255, 255, 255), 1)
    cv2.imshow("Contours", contour_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return contours

def get_document_corners(contours, image):
    for contour in contours:
        epsilon = 0.05 * cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, epsilon, True)
        if len(approx) == 4:
            corner_image = image.copy()
            cv2.drawContours(corner_image, [approx], -1, (0, 255, 0), 2)
            cv2.imshow("Document Corners", corner_image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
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
    (tl, tr, br, bl) = rect
    widthA = np.sqrt(((br[0] - bl[0]) ** 2) + ((br[1] - bl[1]) ** 2))
    widthB = np.sqrt(((tr[0] - tl[0]) **2) + ((tr[1] - tl[1]) ** 2))
    maxWidth = max(int(widthA), int(widthB))
    heightA = np.sqrt(((tr[0] - br[0]) ** 2) + ((tr[1] - br[1]) ** 2))
    heightB = np.sqrt(((tl[0] - bl[0]) ** 2) + ((tl[1] - bl[1]) ** 2))
    maxHeight = max(int(heightA), int(heightB))
    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]], dtype="float32")
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))
    cv2.imshow("Warped Image", warped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return warped

def enhance_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    denoised = cv2.fastNlMeansDenoising(equalized, None, 30, 7, 21)
    cv2.imshow("Enhanced Gray Image", denoised)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return denoised

def enhance_color_image(image):
    contrast_enhanced = cv2.convertScaleAbs(image, alpha=1.0, beta=0)
    denoised_color = cv2.fastNlMeansDenoisingColored(contrast_enhanced, None, 10, 10, 7, 21)
    lab = cv2.cvtColor(denoised_color, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(l)
    lab = cv2.merge((l, a, b))
    equalized = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    cv2.imshow("Enhanced Color Image", equalized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return equalized

image_path = r"C:\Users\majid\Pictures\_118100793_20c0714_025 (1).jpg"
edges, image = preprocess_image(image_path)
if edges is not None and image is not None:
    contours = find_contours(edges)
    corners = get_document_corners(contours, image)
    if corners is not None:
        warped_image = get_perspective_transform(corners, image)
        enhanced_gray_image = enhance_image(warped_image)
        enhanced_color_image = enhance_color_image(warped_image)
        cv2.imshow("Enhanced Gray Image", enhanced_gray_image)
        cv2.imshow("Enhanced Color Image", enhanced_color_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.imwrite("scanned_document_gray.jpg", enhanced_gray_image)
        cv2.imwrite("scanned_document_color.jpg", enhanced_color_image)
    else:
        print("Document corners not found")
else:
    print("Failed to preprocess image")
