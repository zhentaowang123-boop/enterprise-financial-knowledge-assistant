from datetime import datetime


def distance_to_confidence(distance):
    """
    Convert vector distance into a simple confidence score.
    Lower distance = higher confidence.
    """
    try:
        confidence = 1 / (1 + float(distance))
        return round(confidence, 3)
    except Exception:
        return 0.0


def get_document_version(metadata):
    return metadata.get("document_version", "v1.0")


def get_document_source(metadata):
    return metadata.get("document_source", metadata.get("file_name", "Unknown source"))


def get_ingestion_date(metadata):
    return metadata.get("ingestion_date", metadata.get("uploaded_at", "Unknown ingestion date"))


def build_governance_record(text, metadata, distance):
    confidence_score = distance_to_confidence(distance)

    return {
        "document_name": metadata.get("file_name", "Unknown file"),
        "document_type": metadata.get("file_type", "Unknown type"),
        "document_version": get_document_version(metadata),
        "document_source": get_document_source(metadata),
        "ingestion_date": get_ingestion_date(metadata),
        "section": metadata.get("section", "Unknown section"),
        "collection_name": metadata.get("collection_name", "Unknown collection"),
        "retrieval_distance": distance,
        "confidence_score": confidence_score,
        "source_passage": text
    }


def calculate_overall_confidence(retrieved_docs):
    if not retrieved_docs:
        return 0.0

    scores = [
        doc.get("governance", {}).get("confidence_score", 0)
        for doc in retrieved_docs
    ]

    if not scores:
        return 0.0

    return round(sum(scores) / len(scores), 3)