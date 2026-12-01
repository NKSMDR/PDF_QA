import chromadb

# Connect to existing ChromaDB
chroma_client = chromadb.PersistentClient(path="chroma_db")
collection = chroma_client.get_collection(name="bhawan_collection")

# Get all chunks from ChromaDB
all_chunks = collection.get()

# Save to file
with open("retrievedall.txt", "w", encoding="utf-8") as f:
    for i, doc in enumerate(all_chunks["documents"]):
        f.write(f"--- Chunk {i+1} ---\n{doc}\n\n")

print(f"✅ Retrieved {len(all_chunks['documents'])} chunks")
print("Saved to retrieved.txt")