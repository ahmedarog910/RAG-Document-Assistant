
import json
from pathlib import Path

import chromadb
import ollama
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[3]

with open(PROJECT_ROOT / "config.json", encoding="utf-8") as f:
    CONFIG = json.load(f)


class RAGService:

    def __init__(self):
        self.embedding_model = None
        self.collection = None

    def initialize(self):
        self.embedding_model = SentenceTransformer(
            CONFIG["embedding_model"],
            device="cpu"
        )

        client = chromadb.PersistentClient(
            path=str(PROJECT_ROOT / "vector_db")
        )

        self.collection = client.get_collection(
            name=CONFIG["collection_name"]
        )

    def retrieve(self, question, top_k=3):
        count = self.collection.count()

        if count == 0:
            return []

        query_embedding = self.embedding_model.encode(
            question,
            convert_to_numpy=True
        )

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=min(top_k, count)
        )

        retrieved = []

        for doc, metadata in zip(
            results["documents"][0],
            results["metadatas"][0]
        ):
            retrieved.append({
                "text": doc,
                "source": metadata["source"]
            })

        return retrieved

    def generate(self, question, top_k=3):
        documents = self.retrieve(question, top_k)

        if not documents:
            return {
                "answer": "No relevant documents were found.",
                "sources": []
            }

        context = ""

        for doc in documents:
            context += (
                f"\nSource: {doc['source']}\n"
                f"{doc['text']}\n"
            )

        prompt = f"""
You are an educational assistant.
Answer using ONLY the provided context.
If the answer is not in the context, say you could not find it.
Do not invent information.
Mention the source filenames.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

        response = ollama.chat(
            model=CONFIG["llm_model"],
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0.2}
        )

        sources = list(dict.fromkeys(
            doc["source"] for doc in documents
        ))

        return {
            "answer": response["message"]["content"],
            "sources": sources
        }
