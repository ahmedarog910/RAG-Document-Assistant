# RAG-Powered Document Assistant

A Retrieval-Augmented Generation (RAG) application that answers questions using information retrieved from a local document knowledge base. It combines semantic retrieval with a locally running language model to generate context-based answers and display their source documents.

## Features

- Load PDF and TXT documents.
- Clean and split documents into text chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve embeddings using ChromaDB.
- Retrieve relevant context for user questions.
- Generate answers using Ollama.
- Return answers with source-document information.
- FastAPI backend with health and query endpoints.
- Streamlit chat interface.
- API tests using Pytest.

## Technologies

- Python 3.12
- Ollama (`llama3.2:3b`)
- Sentence Transformers (`sentence-transformers/all-MiniLM-L6-v2`)
- ChromaDB
- FastAPI
- Streamlit
- Pandas
- Pytest

## Architecture

The application has an offline document-indexing workflow and an online question-answering workflow.

### Document indexing

1. Load TXT and PDF documents from `data/raw/`.
2. Clean the extracted text.
3. Split documents into chunks using the configured chunk size and overlap.
4. Generate an embedding for each chunk using Sentence Transformers.
5. Store the embeddings, text, and source metadata in a persistent ChromaDB collection.

### Question answering

1. Receive a question through the Streamlit interface.
2. Send the question to the FastAPI `/query` endpoint.
3. Embed the question using the same embedding model.
4. Retrieve the most relevant chunks from ChromaDB.
5. Build a prompt using the retrieved context and the question.
6. Send the prompt to the Ollama model.
7. Return the generated answer and source information to the frontend.

## Project Structure

```text
RAG-Document-Assistant/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── schemas.py
│   │   └── services/
│   │       └── rag_service.py
│   ├── tests/
│   │   └── test_api.py
│   └── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── frontend/
│   └── app.py
├── notebooks/
│   └── rag_pipeline.ipynb
├── config.json
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
└── README.md
```

The `vector_db/` directory is created locally when the knowledge base is built. It is not included in the Git repository. The raw document files are also excluded from Git, so they must be supplied locally before building the knowledge base.

## Knowledge Base

The current knowledge base contains educational TXT documents covering:

- Python Basics
- Machine Learning
- Deep Learning
- Computer Vision
- Object Detection and YOLO
- NLP and Transformers
- Retrieval-Augmented Generation (RAG)

Place the required TXT or PDF files inside `data/raw/`.

## Requirements

- Python 3.12 (Python 3.10 or later is required by the project setup).
- Ollama installed and running locally.
- The Ollama model `llama3.2:3b` downloaded.
- Project dependencies installed from `backend/requirements.txt`.

## Installation and Setup

### 1. Clone the repository

Replace the placeholder with the actual GitHub repository URL:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RAG-Document-Assistant
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Run this command from the project root:

```powershell
python -m pip install -r backend/requirements.txt
```

### 4. Install and prepare Ollama

Install Ollama, then download the model:

```powershell
ollama pull llama3.2:3b
```

Make sure Ollama is running before sending questions to the application.

### 5. Prepare the knowledge base

The raw documents and generated vector database are not included in the Git repository.

1. Add the knowledge-base TXT or PDF files to `data/raw/`.
2. Open `notebooks/rag_pipeline.ipynb` in the project's Python environment.
3. Run the notebook cells to load and process the documents, create embeddings, and build the persistent ChromaDB collection.
4. Confirm that `vector_db/` has been created and that the notebook completes successfully.

The notebook also saves the evaluation results to `data/processed/evaluation_results.csv`.

## Running the Application

Run the backend and frontend in separate terminals. Keep the backend terminal running while using the frontend.

### 1. Start the backend

From the project root:

```powershell
cd backend
python -m uvicorn app.main:app --reload
```

Backend base URL:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 2. Start the frontend

Open a second terminal, navigate to the project root, activate the same virtual environment if needed, and run:

```powershell
python -m streamlit run frontend/app.py
```

Frontend URL:

`http://localhost:8501`

### Backend URL configuration

The `.env.example` file documents the `BACKEND_URL` setting. The frontend reads this value from the process environment. If you need to use a backend URL other than the application's default, set the environment variable in the frontend terminal before starting Streamlit.

For example, in Windows PowerShell:

```powershell
$env:BACKEND_URL = "http://127.0.0.1:8000"
python -m streamlit run frontend/app.py
```

An `.env.example` file is a template; it does not by itself set environment variables.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks the backend health. |
| POST | `/query` | Accepts a question and returns an answer with source information. |

### Example request

```json
{
  "question": "What is Python?",
  "top_k": 3
}
```

Open `http://127.0.0.1:8000/docs` to inspect and test the API interactively.

## Evaluation

The RAG pipeline was tested using a set of 10 questions. The saved evaluation file is:

`data/processed/evaluation_results.csv`

The evaluation records:

- **Context relevance:** Whether the retrieved context is relevant to the question.
- **Answer groundedness:** Whether the generated answer is supported by the retrieved context.
- **Response time:** The recorded response time.
- **Notes and failure cases:** Observations about incomplete retrieval or unsupported answers.

The relevance and groundedness labels in the CSV are manually reviewed labels for this project; they are not scores produced by an automated RAG evaluation framework. The results should be interpreted as a small manual evaluation set, not as a comprehensive benchmark.

## Running Tests

From the project root:

```powershell
python -m pytest backend/tests -v
```

The API tests cover the health endpoint, query handling, and invalid input validation.

## Configuration

`config.json` contains the RAG settings used by the notebook and backend, including the embedding model, Ollama model, ChromaDB collection, chunking parameters, and retrieval settings.

Keep the notebook and backend configuration consistent when changing these values. If the vector database is rebuilt, restart the backend so it reloads the updated collection.

## Notes

- Ollama must be installed and running locally.
- The `llama3.2:3b` model must be downloaded before generating answers.
- The knowledge base must be built before running the backend.
- The raw documents and generated `vector_db/` are local project data and are not included in Git.
- The virtual environment and local environment files should not be committed.
- `.env.example` is a configuration template; set environment variables in the shell when required.
- The Dockerfile and `.dockerignore` are included in the repository. The standard local run instructions above use Python, FastAPI, Streamlit, and Ollama.

## Demo and Screenshots

Add project screenshots before final submission, such as:

- Streamlit chat interface with a sample question and answer.
- An answer showing its source documents.
- FastAPI Swagger documentation.
- Evaluation results.

Also include the live demonstration or recorded video required by the project submission instructions.

## Future Improvements

- Expand the knowledge base with additional reliable documents.
- Improve retrieval quality by experimenting with chunking and retrieval settings.
- Improve answer accuracy and source attribution.
- Expand the evaluation dataset and introduce more systematic evaluation.
