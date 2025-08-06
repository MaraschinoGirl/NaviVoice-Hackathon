import fitz  # pip install pymupdf
from PIL import Image
import pytesseract
import os

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def capture_image(preset="menu"):
    base_path = os.path.join(os.path.dirname(__file__), "..", "media")
    paths = {
        "menu": os.path.join(base_path, "read_menu.pdf"),
        "ingredients": os.path.join(base_path, "ingredient_list.jpg"),
        "shelf": os.path.join(base_path, "store_shelf.jpg"),
    }
    return paths.get(preset)

def read_text_from_image(filename):
    if filename.lower().endswith(".pdf"):
        doc = fitz.open(filename)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()

        print("📄 Extracted menu text:\n", text[:1000])  # ← LOG INSIDE FUNCTION
        return text.strip()

    else:
        image = Image.open(filename)
        text = pytesseract.image_to_string(image)

        print("📸 OCR result:\n", text[:1000])  # ← OPTIONAL: helpful log for JPEGs too
        return text.strip()
