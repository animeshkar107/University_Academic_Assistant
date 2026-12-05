
import requests
from retrieval import retrieve_documents

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def is_greeting(question):

    greetings = [
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening"
    ]

    return question.lower().strip() in greetings


def generate_answer(question):

    # Handle greetings
    if is_greeting(question):
        return (
            "Hello! I am your University Academic Information "
            "Assistant. How can I help you?"
        )

    # Retrieve information from indexed TXT documents
    results = retrieve_documents(question, top_k=3)

    if not results:
        return "I could not find sufficient information in the available documents."

    # Prepare context using retrieved document content
    context = ""

    for result in results:
        context += (
            f"\nDocument: {result['source']}\n"
            f"Content: {result['content']}\n"
        )

    # Generate answer strictly from retrieved context
    prompt = f"""
You are a University Academic Information Assistant.

Your task is to answer the user's question using ONLY
the information provided in the retrieved document context.

STRICT RULES:

1. Use only facts explicitly available in the context.
2. Do not use outside knowledge or assumptions.
3. Do not use predefined answers or memorized evaluation questions.
4. Do not invent missing information.
5. Answer according to the actual document content.
6. If multiple relevant details are present, include them.
7. If the answer is not available in the context, respond:
   "I could not find sufficient information in the available documents."
8. Keep answers clear, accurate and concise.
9. Do not change numerical values, percentages or terminology.

Retrieved Document Context:
{context}

User Question:
{question}

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0
            }
        },
        timeout=180
    )

    response.raise_for_status()

    answer = response.json()["response"].strip()

    # Add document references
    sources = []

    for result in results:
        source = (
            f"- {result['source']} "
            f"(Chunk {result['chunk'] + 1})"
        )

        if source not in sources:
            sources.append(source)

    return answer + "\n\nSources:\n" + "\n".join(sources)


# ==================================================
# TERMINAL TESTING
# ==================================================

if __name__ == "__main__":

    while True:

        question = input("\nAsk your question (or type exit): ")

        if question.lower().strip() == "exit":
            break

        try:
            answer = generate_answer(question)

            print("\nAI Answer:\n")
            print(answer)

        except requests.RequestException as error:
            print("\nOllama connection error:", error)
