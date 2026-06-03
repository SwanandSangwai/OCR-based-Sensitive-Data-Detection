import cv2


# def preprocess_image(path):
#     img = cv2.imread(path)
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     return gray

# def preprocess_image(img):
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]
#     return gray




# def preprocess_image(path):
#     img = cv2.imread(path)

#     if img is None:
#         raise FileNotFoundError(f"Image not found or unreadable: {path}")

#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     return gray



import cv2

def preprocess_image(img):
    """
    Accepts an image array (not a file path)
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    thresh = cv2.threshold(
        blur, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]
    return thresh


