# import cv2

# img = cv2.imread(r"C:\Users\ASUS\Desktop\Project\OCR-Based Sensitive Data Detection Tool\input_files\test.png")

# print("Image loaded:", img is not None)



# import pytesseract
# from PIL import Image

# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# img = Image.open("input_files/test.png")
# print(pytesseract.image_to_string(img))


import os
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(BASE_DIR, "input_files", "test.png")

print("Trying to load:", img_path)

img = Image.open(img_path)
img.show()
