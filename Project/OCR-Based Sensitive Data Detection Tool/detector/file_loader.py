import os
import cv2
from pdf2image import convert_from_path
import numpy as np

POPPLER_PATH = r"C:\poppler\Library\bin"
IMAGE_EXTS = [".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp"]

def load_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    images = []

    if ext in IMAGE_EXTS:
        img = cv2.imread(file_path)
        if img is not None:
            images.append(img)

    elif ext == ".pdf":
        pages = convert_from_path(file_path, dpi=300, poppler_path=POPPLER_PATH)
        for page in pages:
            images.append(cv2.cvtColor(np.array(page), cv2.COLOR_RGB2BGR))

    else:
        raise ValueError("Unsupported file format")

    return images
