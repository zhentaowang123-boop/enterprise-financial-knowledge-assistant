from pathlib import Path
from collections import Counter
from datetime import datetime

import pandas as pd


UPLOAD_DIR = Path("data/uploaded_docs")
SAMPLE_DOCS_DIR = Path("data/sample_financial_docs")
LOG_DIR = Path("data/logs")

QUESTION_LOG_FILE = LOG_DIR / "questions.csv"
FEEDBACK_LOG_FILE = LOG_DIR / "feedback.csv"
AUDIT_LOG_FILE = LOG_DIR / "audit_log.csv"


SUPPORTED_TYPES = [".pdf", ".docx", ".csv", ".xlsx", ".xls"]


def get_all_document_files():
    files = []

    for folder, source_type in [
        (SAMPLE_DOCS_DIR, "sample"),
        (UPLOAD_DIR, "uploaded")
    ]:
        if folder.exists():
            for file in folder.iterdir():
                if file.suffix.lower() in SUPPORTED_TYPES:
                    files.append({
                        "file_name": file.name,
                        "file_type": file.suffix.lower().replace(".", ""),
                        "source_type": source_type,
                        "category": guess_document_category(file.name),
                        "last_modified": datetime.fromtimestamp(
                            file.stat().st_mtime
                        ).isoformat(timespec="seconds")
                    })

    return pd.DataFrame(files)


def guess_document_category(file_name):
    name = file_name.lower()

    if "risk" in name:
        return "Risk Management"
    if "loan" in name:
        return "Loan Data"
    if "portfolio" in name or "investment" in name:
        return "Investment Portfolio"
    if "financial" in name or "revenue" in name or "quarterly" in name:
        return "Financial Reports"
    if "compliance" in name:
        return "Compliance"

    return "General Finance"


def count_documents():
    df = get_all_document_files()

    if df.empty:
        return {
            "uploaded_documents": 0,
            "sample_documents": 0,
            "total_documents": 0
        }

    uploaded_count = len(df[df["source_type"] == "uploaded"])
    sample_count = len(df[df["source_type"] == "sample"])

    return {
        "uploaded_documents": uploaded_count,
        "sample_documents": sample_count,
        "total_documents": len(df)
    }


def load_question_logs():
    if QUESTION_LOG_FILE.exists():
        return pd.read_csv(QUESTION_LOG_FILE)

    return pd.DataFrame(
        columns=[
            "timestamp",
            "question",
            "answer",
            "sources",
            "response_time_seconds"
        ]
    )


def load_feedback_logs():
    if FEEDBACK_LOG_FILE.exists():
        return pd.read_csv(FEEDBACK_LOG_FILE)

    return pd.DataFrame(
        columns=[
            "timestamp",
            "question",
            "answer",
            "sources",
            "feedback",
            "response_time_seconds"
        ]
    )


def load_audit_logs():
    if AUDIT_LOG_FILE.exists():
        return pd.read_csv(AUDIT_LOG_FILE)

    return pd.DataFrame(
        columns=[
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


def get_question_count():
    audit_df = load_audit_logs()

    if not audit_df.empty:
        return len(audit_df)

    return len(load_question_logs())


def get_average_response_time():
    audit_df = load_audit_logs()

    if not audit_df.empty:
        return round(audit_df["response_time_seconds"].mean(), 3)

    question_df = load_question_logs()

    if question_df.empty:
        return 0

    return round(question_df["response_time_seconds"].mean(), 3)


def get_average_confidence():
    audit_df = load_audit_logs()

    if audit_df.empty or "response_confidence" not in audit_df.columns:
        return 0

    return round(audit_df["response_confidence"].mean(), 3)


def get_retrieval_success_rate(threshold=0.4):
    audit_df = load_audit_logs()

    if audit_df.empty or "response_confidence" not in audit_df.columns:
        return 0

    successful = audit_df[audit_df["response_confidence"] >= threshold]

    return round(len(successful) / len(audit_df) * 100, 2)


def get_feedback_stats():
    df = load_feedback_logs()

    if df.empty:
        return {
            "Helpful": 0,
            "Not Helpful": 0
        }

    counts = df["feedback"].value_counts().to_dict()

    return {
        "Helpful": counts.get("Helpful", 0),
        "Not Helpful": counts.get("Not Helpful", 0)
    }


def get_frequent_topics(top_n=10):
    audit_df = load_audit_logs()

    if not audit_df.empty:
        questions = audit_df["question"].dropna()
    else:
        questions = load_question_logs()["question"].dropna()

    if len(questions) == 0:
        return pd.DataFrame(columns=["topic", "count"])

    stopwords = {
        "what", "was", "the", "is", "are", "a", "an", "and", "or",
        "to", "in", "of", "for", "on", "with", "when", "which",
        "how", "does", "do", "did", "be", "by", "from", "about"
    }

    words = []

    for question in questions:
        for word in str(question).lower().replace("?", "").replace(",", "").split():
            if word not in stopwords and len(word) > 2:
                words.append(word)

    counter = Counter(words)
    most_common = counter.most_common(top_n)

    return pd.DataFrame(most_common, columns=["topic", "count"])


def get_role_activity():
    audit_df = load_audit_logs()

    if audit_df.empty or "user_role" not in audit_df.columns:
        return pd.DataFrame(columns=["user_role", "count"])

    role_df = audit_df["user_role"].value_counts().reset_index()
    role_df.columns = ["user_role", "count"]

    return role_df