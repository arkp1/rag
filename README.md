# PDF RAG 

## Overview

This project is a learning-focused implementation of the core retrieval pipeline used in Retrieval-Augmented Generation (RAG) systems.

The goal of this project is to understand the fundamental concepts behind RAG without relying on high-level frameworks such as LangChain.

The application:

1. Reads a PDF document.
2. Extracts text from the document.
3. Splits the text into chunks.
4. Stores the chunks in ChromaDB.
5. Converts queries into embeddings using ChromaDB's embedding functionality.
6. Performs semantic similarity search.
7. Retrieves the most relevant document chunks for a user query.

At this stage, the project implements the **retrieval** component of a RAG pipeline.

---

## Concepts Learned

### PDF Text Extraction

The project uses `pypdf` to extract text from PDF files.

Example flow:

```text
PDF
↓
Extract Text
↓
Raw Text Content
```

---

### Chunking

Large documents cannot be efficiently searched or processed as a single block of text.

The extracted text is split into smaller chunks.

Example:

```text
Document
↓
Chunk 1
Chunk 2
Chunk 3
...
```

Chunking enables more accurate retrieval and reduces the amount of information that must be processed at once.

---

### Embeddings

Embeddings are numerical vector representations of text.

Example:

```text
"Python is used for AI"
↓
[0.12, -0.45, 0.83, ...]
```

Texts with similar meanings produce embeddings that are close together in vector space.

This enables semantic search rather than simple keyword matching.

---

### Vector Database

The project uses ChromaDB as a vector database.

ChromaDB stores:

* Document chunks
* Embeddings
* Metadata
* Unique document identifiers

Unlike traditional databases, vector databases are optimized for similarity search.

---

### Semantic Retrieval

When a user submits a question:

1. The question is converted into an embedding.
2. ChromaDB compares the query embedding against stored document embeddings.
3. The most similar chunks are returned.

Example:

```text
Question:
What is Python?

↓

Relevant Chunks:
Python is an interpreted language...
Python is widely used in AI...
```

This process forms the retrieval layer of a RAG system.

---

## Project Structure

```text
rag/
│
├── data/
│   └── sample.pdf
│
├── chroma_db/
│
├── retrieval.py
│
├── requirements.txt
│
└── README.md
```

---

## Technologies Used

* Python
* ChromaDB
* PyPDF

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Command Prompt

```cmd
venv\Scripts\activate.bat
```

Install dependencies:

```bash
pip install chromadb
pip install pypdf
```

---

## How It Works

### 1. Read PDF

The application loads a PDF document using `PdfReader`.

```python
reader = PdfReader("data/sample.pdf")
```

---

### 2. Extract Text

Text is extracted from every page.

```python
text = ""

for page in reader.pages:
    text += page.extract_text()
```

---

### 3. Create Chunks

The extracted text is divided into fixed-size chunks.

```python
chunk_size = 500

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]
```

---

### 4. Store Chunks

Chunks are stored in ChromaDB.

```python
collection.add(
    documents=chunks,
    ids=[f"id_{i}" for i in range(len(chunks))]
)
```

---

### 5. Query the Database

A user question is submitted.

```python
question = "What is Python?"
```

---

### 6. Retrieve Relevant Chunks

ChromaDB performs semantic similarity search.

```python
results = collection.query(
    query_texts=[question],
    n_results=6
)
```

---

### 7. Display Results

Relevant chunks are returned based on meaning rather than keyword matching.

```python
for doc in results["documents"][0]:
    print(doc)
```

---

## Example

### Question

```text
What is Python?
```

### Retrieved Context

```text
Python is an interpreted, high-level, general-purpose programming language.

Python supports multiple programming paradigms and is widely used in artificial intelligence, web development, automation, and data science.
```

---

## Current Limitations

This project is intentionally simple and focuses only on retrieval.

Current limitations:

* Fixed-size chunking
* No chunk overlap
* Single PDF support
* No metadata tracking
* No page references
* No LLM integration
* No user interface

---

## Learning Outcome

This project demonstrates the core retrieval workflow used by modern RAG systems:

```text
PDF
↓
Text Extraction
↓
Chunking
↓
Embeddings
↓
Vector Database
↓
Similarity Search
↓
Relevant Chunks
```

