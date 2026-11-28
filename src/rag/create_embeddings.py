import json
from pathlib import Path
from sentence_transformers import SentenceTransformer
import chromadb

# Locate the chunks file
input_file = Path("data/chunks/chunks.json")

# Create a permanent ChromaDB database
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Create or access our collection
collection = client.get_or_create_collection(
    name="ip_sakti_documents"
)

# Clear old embeddings before rebuilding
existing_data = collection.get()

if existing_data["ids"]:
    collection.delete(ids=existing_data["ids"])

print("Old embeddings cleared successfully!")

# Load the embedding model
print("Loading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Read all chunks
with open(input_file, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print(f"Total chunks found: {len(chunks)}")

# Process chunks in batches
BATCH_SIZE = 100

for start in range(0, len(chunks), BATCH_SIZE):

    batch = chunks[start:start + BATCH_SIZE]

    texts = [item["text"] for item in batch]

    # Convert text into numerical vectors
    embeddings = model.encode(texts).tolist()

    # Store source and page information
    metadatas = [
        {
            "source": item["source"],
            "page": item["page"]
        }
        for item in batch
    ]

    # Create unique IDs for every chunk
    ids = [
        f"chunk_{i}"
        for i in range(start, start + len(batch))
    ]

    # Store everything in ChromaDB
    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Stored {start + len(batch)} chunks")

print("\nEmbeddings created successfully!")

print(
    "Total stored chunks:",
    collection.count()
)
