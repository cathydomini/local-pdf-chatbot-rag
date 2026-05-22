# README.md

# Local PDF Chatbot with Ollama + RAG

Chat with your PDF files locally using Ollama, Streamlit, ChromaDB, and embeddings.

---

# Project Overview

This project is a local AI-powered PDF chatbot that allows users to:

* Upload PDF files
* Extract PDF text
* Split documents into chunks
* Generate embeddings
* Store vectors in ChromaDB
* Perform semantic search
* Ask questions about the PDF
* Get answers from a local Ollama model

This project implements a basic RAG (Retrieval-Augmented Generation) pipeline.

---

# Features

* Local AI processing
* PDF text extraction
* Semantic search
* Embeddings with sentence-transformers
* Vector database using ChromaDB
* Streamlit web interface
* Ollama local LLM integration
* No cloud API required

---

# Technologies Used

* Python
* Streamlit
* Ollama
* PyMuPDF
* Requests
* sentence-transformers
* ChromaDB

## Highlights

- Fully local AI pipeline
- No OpenAI API required
- Semantic document retrieval
- Vector database integration
- Real-time streaming responses
- Modern chatbot interface
- Persistent ChromaDB storage
- Retrieval-Augmented Generation (RAG)
---

# RAG Architecture

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
ChromaDB Vector Storage
 ↓
Semantic Search
 ↓
Relevant Context
 ↓
Ollama LLM
 ↓
Answer
```

---

# Install Requirements

Open PowerShell or terminal:

```bash
python -m pip install streamlit pymupdf requests sentence-transformers chromadb
```

---

# Install Ollama

Download Ollama:

https://ollama.com/download

Install model:

```bash
ollama pull llama3.2
```

Verify models:

```bash
ollama list
```

---

# Start Ollama

Run:

```bash
ollama run llama3.2
```

Keep Ollama running.

---

# Run The App

Open terminal in the project folder:

```bash
python -m streamlit run main.py
```

Browser should open automatically:

```text
http://localhost:8501
```

---

# Example Questions

* Summarize this document
* What are the key concepts?
* Explain machine learning
* What are the applications of AI?
* Which section discusses computer vision?

---

# Current Limitations

* Basic chunking strategy
* No persistent vector database yet
* Single PDF support
* No OCR for scanned PDFs
* No chat history memory yet

---

# Future Improvements

* Persistent ChromaDB storage
* Multiple PDF support
* OCR for scanned PDFs
* Streaming responses
* Chat history
* Authentication
* Docker deployment
* Advanced chunking strategies

---

# Useful Commands

Install packages:

```bash
python -m pip install streamlit pymupdf requests sentence-transformers chromadb
```

Run app:
Run this command inside the `src` folder:

```bash
python -m streamlit run main.py
```

List Ollama models:

```bash
ollama list
```

Run Ollama model:

```bash
ollama run llama3.2
```

---

# Learning Goals

This project teaches:

* AI integration
* RAG architecture
* Vector databases
* Embeddings
* Semantic search
* Local LLM deployment
* Streamlit web apps
* PDF processing
* AI application development

---

# Suggested Next Steps

* Add chat history
* Add streaming responses
* Support multiple PDFs
* Deploy online
* Add OCR support
* Improve retrieval quality
* Add persistent vector storage

---

# Repository Structure

```text
project-folder/
│
├── app.py
├── README.md
└── sample.pdf
```
