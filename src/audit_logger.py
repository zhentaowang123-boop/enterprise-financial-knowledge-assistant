from pathlib import Path
from datetime import datetime
import csv
import json


LOG_DIR = Path("data/logs")
AUDIT_LOG_FILE = LOG_DIR / "audit_log.csv"


def save_audit_log(user_role, question, answer, sources, response_confidence, response_time):
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    file_exists = AUDIT_LOG_FILE.exists()

    retrieved_documents = [
        {
            "file_name": source.get("file_name"),
            "section": source.get("section"),
            "citation": source.get("citation"),
            "confidence_score": source.get("confidence_score"),
            "document_version": source.get("document_version"),
            "ingestion_date": source.get("ingestion_date")
        }
        for source in sources
    ]

    with open(AUDIT_LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "timestamp",
                "user_role",
                "question",
                "retrieved_documents",
                "ai_response",
                "response_confidence",
                "response_time_seconds",
                "sources"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "user_role": user_role,
            "question": question,
            "retrieved_documents": json.dumps(retrieved_documents),
            "ai_response": answer,
            "response_confidence": response_confidence,
            "response_time_seconds": response_time,
            "sources": "; ".join([source.get("citation", "") for source in sources])
        })