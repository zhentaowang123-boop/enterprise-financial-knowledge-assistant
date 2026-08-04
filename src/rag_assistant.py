import os
import time
import json

import chromadb
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

from src.governance import (
    build_governance_record,
    calculate_overall_confidence
)


load_dotenv()

DB_DIR = "chroma_db"
DEFAULT_COLLECTION = "financial_reports"


def get_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


def get_collection(collection_name=DEFAULT_COLLECTION):
    client = chromadb.PersistentClient(path=DB_DIR)
    return client.get_collection(name=collection_name)


def format_citation(metadata):
    file_name = metadata.get("file_name", "Unknown file")
    file_type = metadata.get("file_type", "")
    section = metadata.get("section", "")

    if file_type == "pdf":
        return f"{file_name}, {section}"

    if file_type == "docx":
        return f"{file_name}, {section}"

    if file_type in ["csv", "xlsx", "xls"]:
        return f"{file_name}, {section}"

    return f"{file_name}, {section}"


def retrieve_documents(question, collection_name=DEFAULT_COLLECTION, n_results=5):
    model = get_embedding_model()
    question_embedding = model.encode([question]).tolist()[0]

    collection = get_collection(collection_name)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )

    retrieved = []

    for i, (doc, metadata, distance) in enumerate(
        zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ),
        start=1
    ):
        governance_record = build_governance_record(
            text=doc,
            metadata=metadata,
            distance=distance
        )

        retrieved.append({
            "source_number": i,
            "text": doc,
            "metadata": metadata,
            "citation": format_citation(metadata),
            "distance": distance,
            "governance": governance_record
        })

    return retrieved


def generate_answer(question, retrieved_docs):
    google_api_key = os.getenv("GOOGLE_API_KEY")
    model_name = os.getenv("GEMINI_MODEL")

    if not google_api_key:
        raise ValueError("GOOGLE_API_KEY is missing in .env")

    if not model_name:
        raise ValueError("GEMINI_MODEL is missing in .env")

    client = genai.Client(api_key=google_api_key)

    context_blocks = []

    for doc in retrieved_docs:
        governance = doc["governance"]

        context_blocks.append(
            f"[Source {doc['source_number']}]\n"
            f"Citation: {doc['citation']}\n"
            f"Confidence Score: {governance['confidence_score']}\n"
            f"Document Version: {governance['document_version']}\n"
            f"Ingestion Date: {governance['ingestion_date']}\n"
            f"Source Passage: {doc['text']}"
        )

    context = "\n\n".join(context_blocks)

    prompt = f"""
You are an enterprise AI governance and compliance assistant for financial services.

Answer the user's question using only the retrieved financial documents below.
Do not use outside knowledge.

If the answer is not found in the retrieved documents, say:
"I could not find this information in the uploaded documents."

When using a source, include its citation.
Keep the answer clear, concise, and business-friendly.

Retrieved documents:
{context}

User question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text


def answer_question(question, collection_name=DEFAULT_COLLECTION):
    start_time = time.perf_counter()

    retrieved_docs = retrieve_documents(
        question=question,
        collection_name=collection_name
    )

    answer = generate_answer(question, retrieved_docs)

    response_time = time.perf_counter() - start_time
    overall_confidence = calculate_overall_confidence(retrieved_docs)

    return {
        "question": question,
        "answer": answer,
        "collection": collection_name,
        "response_time_seconds": round(response_time, 3),
        "response_confidence": overall_confidence,
        "sources": [
            {
                "source_number": doc["source_number"],
                "citation": doc["citation"],
                "file_name": doc["metadata"].get("file_name"),
                "file_type": doc["metadata"].get("file_type"),
                "section": doc["metadata"].get("section"),
                "distance": doc["distance"],
                "confidence_score": doc["governance"]["confidence_score"],
                "document_version": doc["governance"]["document_version"],
                "document_source": doc["governance"]["document_source"],
                "ingestion_date": doc["governance"]["ingestion_date"],
                "source_passage": doc["governance"]["source_passage"]
            }
            for doc in retrieved_docs
        ]
    }


if __name__ == "__main__":
    question = input("Ask a financial question: ")
    result = answer_question(question)
    print(json.dumps(result, indent=2))