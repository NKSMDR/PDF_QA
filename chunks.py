# Step 2: Split text into chunks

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

# Load the extracted text
with open("bhawan_text.txt", "r", encoding="utf-8") as f:
    all_text = f.read()

# Split into chunks
chunks = split_into_chunks(all_text, chunk_size=500, overlap=50)

# # Save chunks to a file to verify
# with open("chunks_check.txt", "w", encoding="utf-8") as f:
#     for i, chunk in enumerate(chunks):
#         f.write(f"\n--- Chunk {i+1} ---\n{chunk}\n")

# print(f"✅ Total chunks: {len(chunks)}")
# print("Open chunks_check.txt to verify the text looks correct")
# Save chunks cleanly - one chunk per line
with open("chunks.txt", "w", encoding="utf-8") as f:
    for chunk in chunks:
        f.write(chunk + "\n<<END>>\n")  # <<END>> marks where each chunk ends

print("✅ Chunks saved to chunks.txt")