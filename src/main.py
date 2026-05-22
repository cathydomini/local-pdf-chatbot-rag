import streamlit as st
import fitz  # PyMuPDF
import requests
import json
from sentence_transformers import SentenceTransformer
import chromadb

# -------------------------------
# PAGE TITLE
# -------------------------------

st.title("📄 Chat With Your PDF (Local · Ollama · ChromaDB)")

# -------------------------------
# LOAD EMBEDDING MODEL
# -------------------------------

@st.cache_resource
def load_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

embedding_model = load_embedding_model()

# -------------------------------
# CREATE / RESET CHROMADB
# -------------------------------

@st.cache_resource
def get_chroma_collection():
    client = chromadb.PersistentClient(path="../chroma_db")
   
    try:
        collection = client.get_collection("pdf_collection")
    except Exception:
        collection = client.create_collection("pdf_collection")

    return collection

collection = get_chroma_collection()

# -------------------------------
# PDF TEXT EXTRACTION
# -------------------------------

def extract_text_from_bytes(pdf_bytes: bytes) -> str:
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text("text")
    return text

# -------------------------------
# SPLIT TEXT INTO CHUNKS
# -------------------------------

def chunk_text(text: str, chunk_size: int = 500, overlap:int = 100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]        
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

# -------------------------------
# OLLAMA CALL (NON-STREAMING RETURN)
# -------------------------------

def ask_ollama(context: str, question: str) -> str:
    prompt = f"""
You are a helpful assistant.

Use the following context to answer the question.

CONTEXT:
{context}

QUESTION:
{question}
"""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": True,
            },
            stream=True,
            timeout = 120,
        )

        full_response = ""
        placeholder = st.empty()
        for line in response.iter_lines():
            if not line:
                continue
            try:
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    token = data["response"]
                    full_response  += token
                    placeholder.markdown(full_response)  
                    
            except json.JSONDecodeError:
                continue

        return full_response

    except requests.exceptions.RequestException as e:
        st.error(f"Error connection erros:{e}")
        return ""

    except Exception as e:
        st.error(f"Unexpected error:{e}")
        return ""

# -------------------------------
# MAIN APP
# -------------------------------

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:
    # Read PDF bytes
    pdf_bytes = uploaded_file.read()

    # Extract text
    pdf_text = extract_text_from_bytes(pdf_bytes)
    st.write("📏 PDF text length:", len(pdf_text))

    # Split into chunks
    chunks = chunk_text(pdf_text, chunk_size=500)
    st.write("🧩 Chunks created:", len(chunks))

    # Store embeddings in ChromaDB
    with st.spinner("Indexing PDF into vector database..."):
        if collection.count() == 0:
            for i, chunk in enumerate(chunks):
                embedding = embedding_model.encode(chunk).tolist()
                collection.add(
                    documents=[chunk],
                    embeddings=[embedding],
                    ids=[f"chunk_{i}"],
                )
    st.success("PDF indexed successfully ✅")

    # User question
    question = st.chat_input("Ask a question about the PDF")

    if question:
        with st.chat_message("user"):
             st.write(question)
        st.write("🔍 Searching relevant content...")

        # Create embedding for question
        query_embedding = embedding_model.encode(question).tolist()

        # Semantic search
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results = 5
        )

        # Combine relevant chunks
        context_chunks = results["documents"][0]
        context = "\n\n".join(context_chunks)

        # Show retrieved context (optional debug)
        with st.expander("Show retrieved context"):
            st.write(context)

        # Ask Ollama
        with st.spinner("Thinking with Ollama..."):
             ask_ollama(context, question)

else:
    st.info("👆 Upload a PDF to get started.")
