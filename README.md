# PDF_QA
# Nepali PDF Q&A

A small project I built to ask questions about a Nepali PDF and get a short answer in both Nepali and English.

## How it works

1. Tesseract reads the Nepali text from each page of the PDF.
2. The text is split into chunks, and Gemini turns each chunk into an embedding.
3. The chunks are stored in ChromaDB so they can be searched later.
4. When you ask a question, the app finds the 3 closest chunks and gives them to Gemini 2.5 Flash, which writes the answer.

## Tech used

Python, Tesseract OCR, Gemini embeddings, Gemini 2.5 Flash, ChromaDB

## How to run

1. Clone the repo:
   ```bash
   git clone https://github.com/NKSMDR/PDF_QA.git
   cd PDF_QA
   ```
2. Install the Python packages:
   ```bash
   pip install google-genai chromadb pdf2image pytesseract pillow python-dotenv
   ```
3. Create a `.env` file in the project folder and add your Gemini API key:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key
   ```
4. Install Tesseract (with the Nepali language data) and Poppler. Then open `all.py` and change the paths to match where they're installed on your computer.
5. Put your PDF in the project folder and name it `bhawan.pdf`, then run:
   ```bash
   python all.py
   ```

## Notes and limitations

- This is a learning project that runs in the terminal, so there's no interface yet.
- OCR is set up for Nepali only. Answers come out in both Nepali and English, but English text in a PDF won't be read well.
- The PDF-reading and indexing lines in `all.py` are commented out. Run them once to add your PDF to ChromaDB before you start asking questions.
- The PDF name and the Tesseract and Poppler paths are written directly in the code, so you'll need to update them for your own setup.
