
import os

DOCUMENTS_FOLDER = "documents"


def load_documents():
    documents = []

    for filename in os.listdir(DOCUMENTS_FOLDER):
        if filename.endswith(".txt"):
            file_path = os.path.join(DOCUMENTS_FOLDER, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            documents.append({
                "filename": filename,
                "content": content
            })

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print("Total documents loaded:", len(docs))

    for doc in docs:
        print("\nDocument:", doc["filename"])
        print("Characters:", len(doc["content"]))
