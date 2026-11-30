# RAG-Powered Document Assistant

A Retrieval-Augmented Generation application that answers questions using local documents.

## Features
- Load PDF and TXT documents.
- Split documents into text chunks.
- Generate embeddings using Sentence Transformers.
- Store embeddings in ChromaDB.
- Retrieve relevant information.
- Generate answers using Ollama.
- FastAPI backend.
- Streamlit chat interface.
- Automated API tests using pytest.

## Technologies
- Python 3.12
- Ollama (llama3.2:3b)
- Sentence Transformers
- ChromaDB
- FastAPI
- Streamlit
- Pytest

## Project Structure
- backend/: API and tests
- data/: document storage
- frontend/: Streamlit application
- notebooks/: RAG pipeline
- vector_db/: local vector database
- config.json: project configuration

## Installation

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL

Create a virtual environment:

    python -m venv .venv

Activate it:

    .venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r backend/requirements.txt

Download the Ollama model:

    ollama pull llama3.2:3b

## Build the Knowledge Base

1. Add documents to data/raw/.
2. Run notebooks/rag_pipeline.ipynb.
3. Generate the embeddings and ChromaDB collection.

## Run Backend

    cd backend
    python -m uvicorn app.main:app --reload

API documentation:
http://127.0.0.1:8000/docs

## Run Frontend

Open another terminal:

    python -m streamlit run frontend/app.py

Frontend:
http://localhost:8501

## Run Tests

From the backend directory:

    python -m pytest -v tests

## API Endpoints

- GET /health
- POST /query

## Notes

Ollama must be running locally.
The vector database and raw documents are generated locally and are not included in Git.
