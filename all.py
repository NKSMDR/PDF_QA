from pdf2image import convert_from_path
import pytesseract
from PIL import Image
from google import genai
from dotenv import load_dotenv
import os
import time
import chromadb
import json

#load api
load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Db banaune
chroma_client = chromadb.PersistentClient(path="chroma_database")

# as a variable for the databse
collection = chroma_client.get_or_create_collection(name="bhawan_collection")

#functions
def pdfreader():
    pytesseract.pytesseract.tesseract_cmd = r"D:\NEXTSTEP\tesseract.exe" 

    #  Path to Poppler bin folder
    my_poppler_path = r"D:\NEXTSTEP\popple\poppler\Library\bin"

    # PDF to process
    pdf_file = "bhawan.pdf"  # change to your PDF

    #  Convert PDF pages to images
    images = convert_from_path(pdf_file, poppler_path=my_poppler_path)

    #  Run OCR on each page and collect text
    all_text = ""
    for i, img in enumerate(images):
        text = pytesseract.image_to_string(img, lang="nep")  # Nepali language
        all_text += f"\n--- Page {i+1} ---\n{text}"

    return all_text


# Split text into chunks
def chunkscreate(text):
    def split_into_chunks(text, chunk_size=500, overlap=50):
        words = text.split()
        chunks = []
        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk = " ".join(words[start:end])
            chunks.append(chunk)
            start += chunk_size - overlap  # overlap so context isn't lost at boundaries

        return chunks

    # Split into chunks
    created_chunks = split_into_chunks(text, chunk_size=500, overlap=50)
    return(created_chunks)

def create_embdedding(chunks):

    # Embed all chunks and save
    all_data = []
    for i, chunk in enumerate(chunks):
        result = gemini_client.models.embed_content(
            model="gemini-embedding-001",
            contents=chunk
        )
        all_data.append({
            "chunk_id": i,
            "text": chunk,
            "embedding": result.embeddings[0].values
        })
        print(f"Embedded chunk {i+1}/{len(chunks)}")
        time.sleep(12)

    return(all_data)

def add_to_chromadb(all_data):

    # Add all chunks to ChromaDB
    for item in all_data:
        collection.add(
            ids=[str(item["chunk_id"])],
            embeddings=[item["embedding"]],
            documents=[item["text"]]
        )
        print(f"Added chunk {item['chunk_id'] + 1}/{len(all_data)}")

    print(f"\n✅ All chunks stored in ChromaDB!")
    print(f"Total documents in collection: {collection.count()}")

    # Peek at first item
    # result = collection.peek(limit=1)
    # print(f"First chunk ID: {result['ids'][0]}")
    # print(f"First chunk text preview: {result['documents'][0][:100]}")


def retrieve(Question):
    embedded_question_response = gemini_client.models.embed_content(
        model="gemini-embedding-001",
        contents=Question
    )

    question_vector = embedded_question_response.embeddings[0].values

    search_results = collection.query(
        query_embeddings = [question_vector],
        n_results=3 #1 kati ota return garne vanera from the db
    )
    matched_chunks = search_results["documents"][0]

    return matched_chunks

def chat(Question,matched_chunks):
    context = "\n\n".join(matched_chunks)
    
    # Create prompt with context and question
    prompt = f"""
    Use the following context to answer the question.
    Give a short and summarized answer only.
    Answer in both English and Nepali.
    Context:
    {context}
    
    Question: {Question}
    Answer in English:
    
    Answer in Nepali:
    """
    
    # Send to Gemini
    response = gemini_client.models.generate_content(
        # model="gemini-2.0-flash-lite",
        model = "gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text

#these are commented because running multiple times can disrupt the db
# text= pdfreader()
# chunks = chunkscreate(text)
# embeded_data= create_embdedding(chunks)
# add_to_chromadb(embeded_data)
# Question = "भवन निर्माण कसरी गर्ने?"
Question = input("enter your question:")
matched_chunks= retrieve(Question)
answer= chat(Question,matched_chunks)
with open("answer.txt", "w", encoding="utf-8") as f:
    f.write(f"Question: {Question}\n\n")
    f.write(answer)

print("✅ Answer saved to answer.txt")