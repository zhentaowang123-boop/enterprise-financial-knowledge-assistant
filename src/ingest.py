from pathlib import Path
from datetime import datetime
import json
import hashlib
import re

import chromadb
from sentence_transformers import SentenceTransformer

from src.document_loader import load_documents_from_folder, load_document


DB_DIR = "chroma_db"
DEFAULT_COLLECTION = "financial_docs"


def clean_collection_name(name):
    name = name.lower().strip()
    name = re.sub(r"[^a-z0-9_-]", "_", name)
    name = name[:60]

    if len(name) < 3:
        name = DEFAULT_COLLECTION

    return name


def get_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


def get_collection(collection_name=DEFAULT_COLLECTION):
    collection_name = clean_collection_name(collection_name)

    client = chromadb.PersistentClient(path=DB_DIR)

    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"description": "Financial knowledge document collection"}
    )

    return collection


def make_record_id(text, metadata):
    raw = f"{metadata.get('file_name')}_{metadata.get('section')}_{metadata.get('chunk_id')}_{text}"
    return hashlib.md5(raw.encode("utf-8")).hexdigest()


def ingest_records(records, collection_name=DEFAULT_COLLECTION):
    if not records:
        return {
            "status": "no_documents",
            "message": "No supported documents found."
        }

    collection_name = clean_collection_name(collection_name)
    collection = get_collection(collection_name)

    model = get_embedding_model()

    documents = []
    metadatas = []
    ids = []

    uploaded_at = datetime.now().isoformat(timespec="seconds")

    for record in records:
        text = record["text"]
        metadata = record["metadata"]

        metadata["collection_name"] = collection_name
        metadata["uploaded_at"] = uploaded_at

        documents.append(text)
        metadatas.append(metadata)
        ids.append(make_record_id(text, metadata))

    embeddings = model.encode(documents).tolist()

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids,
        embeddings=embeddings
    )

    return {
        "status": "success",
        "collection": collection_name,
        "chunks_stored": len(documents),
        "database": DB_DIR
    }


def ingest_folder(folder_path, collection_name=DEFAULT_COLLECTION):
    records = load_documents_from_folder(folder_path)
    return ingest_records(records, collection_name)


def ingest_single_file(file_path, collection_name=DEFAULT_COLLECTION):
    records = load_document(file_path)
    return ingest_records(records, collection_name)


if __name__ == "__main__":
    folder = Path("data/sample_financial_docs")

    result = ingest_folder(
        folder_path=folder,
        collection_name="financial_reports"
    )

    print(json.dumps(result, indent=2))