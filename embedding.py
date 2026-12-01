from google import genai
from dotenv import load_dotenv
import os
import json
import time

# Load API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Load chunks from file
with open("chunks.txt", "r", encoding="utf-8") as f:
    content = f.read()

# Split and clean chunks
chunks = []
for c in content.split("<<END>>"):
    if c.strip():
        chunks.append(c.strip())

print(f"✅ Loaded {len(chunks)} chunks")

# Embed all chunks and save
all_data = []
for i, chunk in enumerate(chunks):
    result = client.models.embed_content(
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

# Save to file
with open("embeddings.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print(f"\n✅ All embeddings saved to embeddings.json!")