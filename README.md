# Enterprise AI Governance & Compliance Assistant

This project extends the Enterprise Financial Knowledge Assistant into an enterprise-grade AI governance and compliance platform for financial services. The system uses Retrieval-Augmented Generation (RAG) to answer questions from financial documents while adding governance, traceability, role-based access, audit logging, evaluation metrics, and administrative dashboards.

## Project Objective

The objective of this project is to build a financial knowledge assistant that can answer questions from uploaded documents while supporting responsible AI use in an enterprise environment.

The system is designed to demonstrate:

* Document ingestion and retrieval
* Role-based access control
* Source citations and source passages
* Document version and ingestion tracking
* Confidence scores for retrieved information
* Compliance and audit logging
* Knowledge management dashboard
* AI evaluation metrics
* Governance documentation

## Key Features

### 1. RAG-Based Financial Question Answering

Users can ask questions about uploaded financial documents. The system retrieves relevant document passages from ChromaDB and uses Gemini API to generate grounded answers.

### 2. Multi-Format Document Support

The application supports:

* PDF
* Word `.docx`
* CSV
* Excel `.xlsx` / `.xls`

### 3. Role-Based Access Control

The system includes four user roles:

* Administrator
* Compliance Officer
* Financial Advisor
* Read-only User

Each role has different permissions for uploading documents, asking questions, viewing governance information, and accessing audit/dashboard features.

### 4. AI Governance Layer

The system tracks governance metadata for retrieved information, including:

* Document version
* Document source
* Ingestion date
* Source passage
* Retrieval confidence score
* Response confidence score

### 5. Source Citations

Each AI response includes citations showing where the supporting information came from.

Example citations:

```text
quarterly_financial_report.pdf, page 1
financial_risk_policy.docx, paragraph chunk 0
loan_performance.csv, row 4
investment_portfolio_summary.xlsx, sheet Holdings, row 1
```

### 6. Compliance and Audit Logging

The system logs:

* Timestamp
* User role
* User question
* Retrieved documents
* AI response
* Response confidence
* Response time
* Source citations

Audit logs are saved locally and displayed in the dashboard.

### 7. Knowledge Management Dashboard

The dashboard displays:

* Number of documents
* Document categories
* Upload history
* Most frequently asked topics
* Retrieval success rate
* Average response time
* Average response confidence
* User role activity
* Feedback statistics
* Audit logs

### 8. AI Evaluation Framework

The evaluation framework measures:

* Retrieval accuracy
* Citation accuracy
* Hallucination rate
* User satisfaction estimate
* Average response latency

Evaluation results are saved in:

```bash
evaluation/governance_evaluation_results.csv
evaluation/evaluation_report.md
```

## Tech Stack

* Python
* Streamlit
* ChromaDB
* Sentence Transformers
* Google Gemini API
* pandas
* pypdf
* python-docx
* openpyxl
* plotly
* dotenv

## Project Structure

```bash
enterprise-financial-knowledge-assistant/
├── app.py
├── admin_dashboard.py
├── src/
│   ├── auth.py
│   ├── governance.py
│   ├── audit_logger.py
│   ├── evaluation_metrics.py
│   ├── document_loader.py
│   ├── ingest.py
│   ├── rag_assistant.py
│   ├── feedback.py
│   ├── analytics.py
│   └── __init__.py
├── data/
│   ├── sample_financial_docs/
│   ├── uploaded_docs/
│   └── logs/
├── scripts/
│   └── create_sample_docs.py
├── governance/
│   └── AI_Governance_Documentation.md
├── evaluation/
│   ├── evaluation_report.md
│   └── governance_evaluation_results.csv
├── diagrams/
│   └── architecture_diagram.md
├── reports/
│   └── Executive_Report.md
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Setup Instructions

Create and activate the conda environment:

```bash
conda create -n ragassistant python=3.11 -y
conda activate ragassistant
```

Install packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_ai_studio_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

The `.env` file should not be uploaded to GitHub.

## Create Sample Financial Documents

Run:

```bash
python scripts/create_sample_docs.py
```

This creates sample financial documents in:

```bash
data/sample_financial_docs/
```

## Build the Vector Database

Run:

```bash
python -m src.ingest
```

This loads the sample financial documents, creates embeddings, and stores them in ChromaDB.

## Run the Main Application

Run:

```bash
streamlit run app.py
```

The main app supports:

* User role selection
* Financial document upload
* RAG-based question answering
* Source citations
* Governance details
* Conversation history
* Helpful / Not Helpful feedback

Example questions:

```text
What was the Q2 revenue?
What was the Q2 operating margin?
Which loan has high default risk?
When is liquidity risk considered high?
What is the allocation to US Equities?
```

## Run the Governance Dashboard

Run:

```bash
streamlit run admin_dashboard.py
```

The dashboard shows document management, audit logs, user role activity, response confidence, retrieval success rate, feedback statistics, and frequently asked topics.

## Run AI Evaluation

Run:

```bash
python -m src.evaluation_metrics
```

This generates:

```bash
evaluation/governance_evaluation_results.csv
evaluation/evaluation_report.md
```

## Architecture Diagram

The architecture diagram is available at:

```bash
diagrams/architecture_diagram.md
```

## Governance Documentation

The AI governance documentation is available at:

```bash
governance/AI_Governance_Documentation.md
```

## Security Notes

This project is a prototype. It uses sample financial documents and should not be used with confidential client data without stronger security controls.

Important production improvements would include:

* Real user login
* Database-level permissions
* Secure document storage
* Encrypted audit logs
* Role-based document access
* Deployment monitoring
* Automated testing
* Stronger confidence calibration

## Limitations

Current limitations include:

* Role-based access is simulated in the Streamlit interface.
* Logs are stored locally as CSV files.
* Confidence scores are based on vector distance and are only prototype-level.
* The citation system shows document and section, but not exact highlighted sentences.
* The system uses sample financial documents instead of real enterprise data.
* There is no production deployment setup yet.

## Future Improvements

Future improvements could include:

* Document version history
* Citation confidence scoring
* Conversation memory across sessions
* User authentication
* Role-based document permissions
* Audit log export
* Automated testing
* Performance benchmarking
* Cloud deployment
* Monitoring dashboard
* More advanced retrieval evaluation

## Demo Video

A five-minute demonstration video should show:

1. Main application launch
2. User role selection
3. Document upload and indexing
4. Question answering with citations
5. Governance details and source passages
6. Feedback submission
7. Audit / knowledge management dashboard
8. Evaluation report and documentation
