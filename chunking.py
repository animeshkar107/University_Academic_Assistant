
from ingestion import load_documents


def split_text(text, chunk_size=800):
    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        paragraph = paragraph.strip()

        if not paragraph:
            continue

        if len(current_chunk) + len(paragraph) > chunk_size:
            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = paragraph
        else:
            if current_chunk:
                current_chunk += "\n\n" + paragraph
            else:
                current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


if __name__ == "__main__":
    documents = load_documents()

    for doc in documents:
        chunks = split_text(doc["content"])

        print("\nDocument:", doc["filename"])

        for i, chunk in enumerate(chunks):
            print(f"\nChunk {i + 1}:")
            print(chunk)
            print("-" * 50)
