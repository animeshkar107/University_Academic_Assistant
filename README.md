# University Academic Information Assistant

An AI-powered academic information assistant built using **Retrieval-Augmented Generation (RAG)**. It answers academic queries by retrieving relevant information from a collection of documents and generating context-based responses using a locally running Large Language Model.

## Project Overview

The University Academic Information Assistant is designed to make academic information easier to access. Users can ask questions about academic regulations, CSE syllabus details, and admission guidelines through a simple Streamlit chat interface.

Instead of relying only on the language model's general knowledge, the system retrieves relevant information from its document collection before generating an answer. It also provides source references and avoids answering questions when sufficient information is unavailable.

## Features

- **Document Ingestion:** Loads academic information from TXT files.
- **Text Chunking:** Divides documents into smaller, meaningful sections.
- **Semantic Embeddings:** Converts text into numerical representations using Sentence Transformers.
- **Vector Database:** Stores and searches document embeddings using ChromaDB.
- **Contextual Retrieval:** Retrieves relevant document chunks based on user queries.
- **AI Response Generation:** Uses Llama 3.2 through Ollama to generate answers.
- **Source References:** Provides references to the documents used for generating answers.
- **Abstention:** Avoids generating unsupported answers when relevant information is unavailable.
- **Interactive Interface:** Provides a chat-based interface using Streamlit.
- **Evaluation:** Includes an evaluation script with 30 test questions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Ollama | Local LLM runtime |
| Llama 3.2 | Language model |

## Project Structure

```text
University_Academic_Assistant/
│
├── documents/
│   ├── academic_regulations.txt
│   ├── cse_syllabus.txt
│   └── admission_guidelines.txt
│
├── vectorstore/
│
├── app.py
├── ingestion.py
├── chunking.py
├── embeddings.py
├── indexing.py
├── retrieval.py
├── generation.py
├── evaluation.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## RAG Workflow

The project follows a Retrieval-Augmented Generation workflow:

1. **Ingestion:** Loads academic documents from the documents folder.
2. **Chunking:** Splits documents into smaller text chunks.
3. **Embedding:** Converts the chunks into vector representations.
4. **Indexing:** Stores the embeddings in ChromaDB.
5. **Retrieval:** Searches for relevant chunks based on the user's question.
6. **Generation:** Sends the retrieved context to Llama 3.2 through Ollama.
7. **Response:** Generates a context-based answer with source references.
8. **Evaluation:** Tests the assistant using predefined questions.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/animeshkar107/University_Academic_Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd University_Academic_Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv myvenv
```

Activate it on Windows:

```bash
myvenv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and Run Ollama

Download Ollama from:

https://ollama.com/

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

### 6. Build the Vector Database

Run the indexing script:

```bash
python indexing.py
```

This processes the documents, generates embeddings, and stores them in ChromaDB.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Evaluation

The project includes an `evaluation.py` script containing 30 predefined questions.

The evaluation covers:

- Academic regulations
- CSE syllabus
- Admission guidelines
- Answerable questions
- Unanswerable questions

Run the evaluation script using:

```bash
python evaluation.py
```

The assistant is designed to provide answers based on retrieved document content and abstain when sufficient supporting information is unavailable.

## Knowledge Base

The project uses three sample academic documents:

- `academic_regulations.txt`
- `cse_syllabus.txt`
- `admission_guidelines.txt`

**Note:** These documents contain fictional sample academic information for demonstration and project evaluation. They should not be treated as official university regulations or admission policies.

## Future Improvements

- Support for PDF and HTML document ingestion.
- Improved retrieval accuracy and relevance.
- Support for larger academic document collections.
- Enhanced evaluation using additional test questions.
- Improved user interface and conversation management.

## Author

**Animesh Kar**

B.Tech Computer Science and Engineering

## License

This project is developed for educational and academic purposes.
