
from ingestion import load_documents
from chunking import split_text
from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

documents = load_documents()

all_chunks = []

# Split documents into chunks
for doc in documents:
    chunks = split_text(doc["content"])

    for chunk in chunks:
        all_chunks.append(chunk)

# Generate embeddings
embeddings = model.encode(all_chunks)

print("Total chunks:", len(all_chunks))
print("Embedding shape:", embeddings.shape)
print("Embedding generation completed!")
