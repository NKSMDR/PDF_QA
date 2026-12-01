import chromadb
import json

# Load embeddings from file
with open("embeddings.json", "r", encoding="utf-8") as f:
    all_data = json.load(f)

print(f"✅ Loaded {len(all_data)} embeddings")

# Create ChromaDB client - this creates a folder called "chroma_db" on your computer
client = chromadb.PersistentClient(path="chroma_db")

# Create a collection - like a table in a database
collection = client.get_or_create_collection(name="bhawan_collection")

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
result = collection.peek(limit=1)
print(f"First chunk ID: {result['ids'][0]}")
print(f"First chunk text preview: {result['documents'][0][:100]}")