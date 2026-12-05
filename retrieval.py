
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="vectorstore")

collection = client.get_or_create_collection(
    name="university_documents"
)


def retrieve_documents(question, top_k=5):

    if collection.count() == 0:
        return []

    question_embedding = model.encode(question).tolist()

    results = collection.query(
    query_embeddings=[question_embedding],
    n_results=min(top_k, collection.count()),
    include=["documents", "metadatas", "distances"]
)

    retrieved_chunks = []

    for i in range(len(results["documents"][0])):
        retrieved_chunks.append({
            "content": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "chunk": results["metadatas"][0][i]["chunk"]
        })

    return retrieved_chunks


if __name__ == "__main__":

    while True:

        question = input("\nEnter your question (or type exit): ")

        if question.lower() == "exit":
            break

        results = retrieve_documents(question)

        print("\nRetrieved information:\n")

        for result in results:
            print("Source:", result["source"])
            print("Content:", result["content"])
            print("-" * 50)
