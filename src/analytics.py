from pathlib import Path
from collections import Counter

import pandas as pd


UPLOAD_DIR = Path("data/uploaded_docs")
SAMPLE_DOCS_DIR = Path("data/sample_financial_docs")
LOG_DIR = Path("data/logs")
QUESTION_LOG_FILE = LOG_DIR / "questions.csv"
FEEDBACK_LOG_FILE = LOG_DIR / "feedback.csv"


def count_documents():
    supported_types = [".pdf", ".docx", ".csv", ".xlsx", ".xls"]

    uploaded_count = 0
    sample_count = 0

    if UPLOAD_DIR.exists():
        uploaded_count = len([
            file for file in UPLOAD_DIR.iterdir()
            if file.suffix.lower() in supported_types
        ])

    if SAMPLE_DOCS_DIR.exists():
        sample_count = len([
            file for file in SAMPLE_DOCS_DIR.iterdir()
            if file.suffix.lower() in supported_types
        ])

    return {
        "uploaded_documents": uploaded_count,
        "sample_documents": sample_count,
        "total_documents": uploaded_count + sample_count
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


def get_question_count():
    df = load_question_logs()
    return len(df)


def get_average_response_time():
    df = load_question_logs()

    if df.empty:
        return 0

    return round(df["response_time_seconds"].mean(), 3)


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
    df = load_question_logs()

    if df.empty:
        return pd.DataFrame(columns=["topic", "count"])

    stopwords = {
        "what", "was", "the", "is", "are", "a", "an", "and", "or",
        "to", "in", "of", "for", "on", "with", "when", "which",
        "how", "does", "do", "did", "be", "by", "from", "about"
    }

    words = []

    for question in df["question"].dropna():
        for word in str(question).lower().replace("?", "").replace(",", "").split():
            if word not in stopwords and len(word) > 2:
                words.append(word)

    counter = Counter(words)
    most_common = counter.most_common(top_n)

    return pd.DataFrame(most_common, columns=["topic", "count"])