
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import QueryRequest, QueryResponse, HealthResponse
from app.services.rag_service import RAGService


@asynccontextmanager
async def lifespan(app: FastAPI):
    rag_service = RAGService()
    rag_service.initialize()
    app.state.rag = rag_service
    yield


app = FastAPI(
    title="RAG Document Assistant API",
    description="An API for asking questions about uploaded documents.",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/health", response_model=HealthResponse)
def health_check(request: Request):
    rag = request.app.state.rag

    return {
        "status": "healthy",
        "document_count": rag.collection.count(),
        "model": "llama3.2:3b"
    }


@app.post("/query", response_model=QueryResponse)
def query_documents(
    request_data: QueryRequest,
    request: Request
):
    try:
        rag = request.app.state.rag

        result = rag.generate(
            request_data.question,
            request_data.top_k
        )

        return {
            "question": request_data.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
