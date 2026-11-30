
import importlib
from fastapi.testclient import TestClient


class FakeCollection:
    def count(self):
        return 5


class FakeRAGService:
    def __init__(self):
        self.collection = FakeCollection()

    def initialize(self):
        pass

    def generate(self, question, top_k=3):
        return {
            "answer": "Python is a programming language.",
            "sources": ["python_basics.txt"]
        }


def create_test_client(monkeypatch):
    main_module = importlib.import_module("app.main")

    monkeypatch.setattr(
        main_module,
        "RAGService",
        FakeRAGService
    )

    return TestClient(main_module.app)


def test_health_endpoint(monkeypatch):
    client = create_test_client(monkeypatch)

    with client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["document_count"] == 5


def test_query_endpoint(monkeypatch):
    client = create_test_client(monkeypatch)

    with client:
        response = client.post(
            "/query",
            json={
                "question": "What is Python?",
                "top_k": 3
            }
        )

    assert response.status_code == 200
    assert response.json()["answer"] == "Python is a programming language."
    assert "python_basics.txt" in response.json()["sources"]


def test_invalid_query(monkeypatch):
    client = create_test_client(monkeypatch)

    with client:
        response = client.post(
            "/query",
            json={
                "question": "A",
                "top_k": 3
            }
        )

    assert response.status_code == 422
