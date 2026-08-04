from pathlib import Path
from datetime import datetime
import csv

from src.rag_assistant import answer_question


EVALUATION_DIR = Path("evaluation")
EVALUATION_DIR.mkdir(parents=True, exist_ok=True)

RESULTS_FILE = EVALUATION_DIR / "governance_evaluation_results.csv"
REPORT_FILE = EVALUATION_DIR / "evaluation_report.md"


TEST_CASES = [
    {
        "question": "What was the Q2 revenue?",
        "expected_source": "quarterly_financial_report.pdf",
        "expected_keywords": ["2.4 million", "revenue", "Q2"]
    },
    {
        "question": "What was the Q2 operating margin?",
        "expected_source": "quarterly_financial_report.pdf",
        "expected_keywords": ["35.4", "operating margin"]
    },
    {
        "question": "What were the largest expense categories?",
        "expected_source": "quarterly_financial_report.pdf",
        "expected_keywords": ["employee compensation", "cloud software", "contractor payments"]
    },
    {
        "question": "When is liquidity risk considered high?",
        "expected_source": "financial_risk_policy.docx",
        "expected_keywords": ["cash reserves", "three months", "operating expenses"]
    },
    {
        "question": "Who must review high-risk client recommendations?",
        "expected_source": "financial_risk_policy.docx",
        "expected_keywords": ["senior analyst", "review"]
    },
    {
        "question": "Which loan has high default risk?",
        "expected_source": "loan_performance.csv",
        "expected_keywords": ["L004", "High", "Default Watch"]
    },
    {
        "question": "Which loan is late?",
        "expected_source": "loan_performance.csv",
        "expected_keywords": ["L002", "Late"]
    },
    {
        "question": "What is the allocation to US Equities?",
        "expected_source": "investment_portfolio_summary.xlsx",
        "expected_keywords": ["US Equities", "42"]
    },
    {
        "question": "What is the allocation to bonds?",
        "expected_source": "investment_portfolio_summary.xlsx",
        "expected_keywords": ["Bonds", "25"]
    },
    {
        "question": "What is the technology sector allocation?",
        "expected_source": "investment_portfolio_summary.xlsx",
        "expected_keywords": ["Technology", "24"]
    }
]


def check_retrieval_accuracy(result, expected_source):
    sources = result.get("sources", [])

    for source in sources:
        if expected_source in source.get("file_name", ""):
            return True

    return False


def check_citation_accuracy(result, expected_source):
    answer = result.get("answer", "")
    sources = result.get("sources", [])

    has_source_reference = "Source" in answer or "[" in answer

    source_found = any(
        expected_source in source.get("file_name", "")
        for source in sources
    )

    return has_source_reference and source_found


def check_hallucination(result, expected_keywords):
    answer = result.get("answer", "").lower()

    matched_keywords = 0

    for keyword in expected_keywords:
        if keyword.lower() in answer:
            matched_keywords += 1

    if matched_keywords == 0:
        return True

    return False


def estimate_user_satisfaction(retrieval_correct, citation_correct, hallucination):
    if retrieval_correct and citation_correct and not hallucination:
        return "High"
    if retrieval_correct and not hallucination:
        return "Medium"
    return "Low"


def run_evaluation():
    rows = []

    total_latency = 0
    retrieval_correct_count = 0
    citation_correct_count = 0
    hallucination_count = 0
    high_satisfaction_count = 0

    for index, case in enumerate(TEST_CASES, start=1):
        print(f"Evaluating {index}/{len(TEST_CASES)}: {case['question']}")

        result = answer_question(case["question"])

        retrieval_correct = check_retrieval_accuracy(
            result,
            case["expected_source"]
        )

        citation_correct = check_citation_accuracy(
            result,
            case["expected_source"]
        )

        hallucination = check_hallucination(
            result,
            case["expected_keywords"]
        )

        user_satisfaction = estimate_user_satisfaction(
            retrieval_correct,
            citation_correct,
            hallucination
        )

        response_time = result.get("response_time_seconds", 0)
        response_confidence = result.get("response_confidence", 0)

        total_latency += response_time

        if retrieval_correct:
            retrieval_correct_count += 1

        if citation_correct:
            citation_correct_count += 1

        if hallucination:
            hallucination_count += 1

        if user_satisfaction == "High":
            high_satisfaction_count += 1

        rows.append({
            "question_number": index,
            "question": case["question"],
            "expected_source": case["expected_source"],
            "answer": result.get("answer", ""),
            "retrieval_correct": retrieval_correct,
            "citation_correct": citation_correct,
            "hallucination_detected": hallucination,
            "response_confidence": response_confidence,
            "response_latency_seconds": response_time,
            "user_satisfaction_estimate": user_satisfaction,
            "sources": "; ".join([
                source.get("citation", "")
                for source in result.get("sources", [])
            ])
        })

    with open(RESULTS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "question_number",
                "question",
                "expected_source",
                "answer",
                "retrieval_correct",
                "citation_correct",
                "hallucination_detected",
                "response_confidence",
                "response_latency_seconds",
                "user_satisfaction_estimate",
                "sources"
            ]
        )
        writer.writeheader()
        writer.writerows(rows)

    total_questions = len(TEST_CASES)

    retrieval_accuracy = retrieval_correct_count / total_questions * 100
    citation_accuracy = citation_correct_count / total_questions * 100
    hallucination_rate = hallucination_count / total_questions * 100
    user_satisfaction_rate = high_satisfaction_count / total_questions * 100
    average_latency = total_latency / total_questions

    report = f"""# AI Evaluation Report

Generated on: {datetime.now().isoformat(timespec="seconds")}

## Evaluation Overview

This evaluation tests the Enterprise AI Governance & Compliance Assistant using {total_questions} financial questions. The test questions cover financial reports, risk policy, loan data, and investment portfolio data.

## Metrics

| Metric | Result |
|---|---:|
| Retrieval Accuracy | {retrieval_accuracy:.2f}% |
| Citation Accuracy | {citation_accuracy:.2f}% |
| Hallucination Rate | {hallucination_rate:.2f}% |
| High User Satisfaction Estimate | {user_satisfaction_rate:.2f}% |
| Average Response Latency | {average_latency:.3f} seconds |

## Metric Definitions

Retrieval accuracy measures whether the expected source document appeared in the retrieved sources.

Citation accuracy measures whether the answer included source references and the expected source was retrieved.

Hallucination rate estimates whether the response failed to include expected factual keywords from the source documents.

User satisfaction is estimated based on retrieval correctness, citation correctness, and hallucination detection.

Average response latency measures the average time needed to retrieve documents and generate an answer.

## Observations

The assistant performs best when the answer is clearly stated in the uploaded financial documents. Source citations and governance metadata improve transparency because users can see which document, section, and passage supported the answer.

Some retrieved sources may be less relevant than the top source. This means retrieval ranking could still be improved. The current confidence score is based on vector distance, so it should be treated as a simple prototype score rather than a final enterprise-grade confidence model.

## Recommendations

Future improvements should include stronger retrieval evaluation, more detailed citation validation, automated regression testing, and better confidence calibration. The system should also include role-based access enforcement at the database level before being used in a real enterprise environment.
"""

    REPORT_FILE.write_text(report, encoding="utf-8")

    print("\nEvaluation completed.")
    print(f"Results saved to: {RESULTS_FILE}")
    print(f"Report saved to: {REPORT_FILE}")


if __name__ == "__main__":
    run_evaluation()