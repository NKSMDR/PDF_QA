from pdf2image import convert_from_path
import pytesseract
from PIL import Image

# Path to system Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = r"D:\NEXTSTEP\tesseract.exe" 

# 2️ Path to Poppler bin folder
my_poppler_path = r"D:\NEXTSTEP\popple\poppler\Library\bin"

# 3️ PDF to process
pdf_file = "bhawan.pdf"  # change to your PDF

# 4️ Convert PDF pages → images
images = convert_from_path(pdf_file, poppler_path=my_poppler_path)

# 5️ Run OCR on each page and collect text
all_text = ""
for i, img in enumerate(images):
    text = pytesseract.image_to_string(img, lang="nep")  # Nepali language
    all_text += f"\n--- Page {i+1} ---\n{text}"

# 6️⃣ Save to UTF-8 text file
with open("bhawan_text.txt", "w", encoding="utf-8") as f:
    f.write(all_text)

print("✅ OCR complete. Text saved to bhawan_text.txt")