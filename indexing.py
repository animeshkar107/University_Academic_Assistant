
import chromadb
from sentence_transformers import SentenceTransformer
from ingestion import load_documents
from chunking import split_text

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create persistent ChromaDB storage
client = chromadb.PersistentClient(path="vectorstore")

collection = client.get_or_create_collection(
    name="university_documents"
)

documents = load_documents()

all_chunks = []
all_metadata = []
all_ids = []

# Process documents
for doc in documents:
    chunks = split_text(doc["content"])

    for i, chunk in enumerate(chunks):
        all_chunks.append(chunk)

        all_metadata.append({
            "source": doc["filename"],
            "chunk": i
        })

        all_ids.append(f'{doc["filename"]}_{i}')

# Generate embeddings
embeddings = model.encode(all_chunks).tolist()

# Store in ChromaDB
if all_chunks:
    collection.upsert(
        ids=all_ids,
        documents=all_chunks,
        embeddings=embeddings,
        metadatas=all_metadata
    )

print("Documents indexed successfully!")
print("Total chunks stored:", collection.count())
