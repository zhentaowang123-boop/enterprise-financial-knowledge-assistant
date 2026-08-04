# AI Evaluation Report

Generated on: 2026-08-04T01:12:59

## Evaluation Overview

This evaluation tests the Enterprise AI Governance & Compliance Assistant using 10 financial questions. The test questions cover financial reports, risk policy, loan data, and investment portfolio data.

## Metrics

| Metric | Result |
|---|---:|
| Retrieval Accuracy | 90.00% |
| Citation Accuracy | 30.00% |
| Hallucination Rate | 10.00% |
| High User Satisfaction Estimate | 30.00% |
| Average Response Latency | 10.962 seconds |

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
