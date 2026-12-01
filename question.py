import chromadb
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

chroma_client = chromadb.PersistentClient(path = "chroma_db")
collection = chroma_client.get_collection(name="bhawan_collection")

all_chunks = collection.get()

question = "भवन निर्माण कसरी गर्ने?"

embedded_question_response = gemini_client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)

question_vector = embedded_question_response.embeddings[0].values

search_results = collection.query(
    query_embeddings = [question_vector],
    n_results=1  #3
)
matched_chunks = search_results["documents"][0]

# for i, chunk in enumerate(matched_chunks):
#     print(f"\n--- Result {i+1} ---\n{chunk[:200]}")

with open("retrieved.txt", "w", encoding="utf-8") as f:
    for i, chunk in enumerate(matched_chunks):
        f.write(f"--- Chunk {i+1} ---\n{chunk}\n\n")