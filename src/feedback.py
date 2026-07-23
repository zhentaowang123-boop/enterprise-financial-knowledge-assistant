from pathlib import Path
from datetime import datetime
import csv


LOG_DIR = Path("data/logs")
QUESTION_LOG_FILE = LOG_DIR / "questions.csv"
FEEDBACK_LOG_FILE = LOG_DIR / "feedback.csv"


def save_question_log(question, answer, sources, response_time):
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    file_exists = QUESTION_LOG_FILE.exists()

    with open(QUESTION_LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "timestamp",
                "question",
                "answer",
                "sources",
                "response_time_seconds"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "question": question,
            "answer": answer,
            "sources": sources,
            "response_time_seconds": response_time
        })


def save_feedback(question, answer, sources, feedback, response_time):
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    file_exists = FEEDBACK_LOG_FILE.exists()

    with open(FEEDBACK_LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "timestamp",
                "question",
                "answer",
                "sources",
                "feedback",
                "response_time_seconds"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "question": question,
            "answer": answer,
            "sources": sources,
            "feedback": feedback,
            "response_time_seconds": response_time
        })