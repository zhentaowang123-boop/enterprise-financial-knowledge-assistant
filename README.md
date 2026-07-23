# Enterprise Financial Knowledge Assistant

This project is an enterprise-style financial knowledge assistant built with Retrieval-Augmented Generation (RAG). It allows users to upload financial documents, organize them into searchable collections, ask questions, receive answers with source citations, and review usage data through an admin dashboard.

## Project Objective

The goal of this project is to expand a basic RAG assistant into a more practical enterprise knowledge platform for financial services.

The application supports:

* Uploading multiple financial documents
* Reading PDF, Word, CSV, and Excel files
* Organizing documents into searchable collections
* Retrieving relevant document content
* Generating answers using Gemini API
* Showing source citations for each answer
* Maintaining conversation history
* Saving user feedback
* Displaying usage statistics in an admin dashboard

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
│   ├── document_loader.py
│   ├── ingest.py
│   ├── rag_assistant.py
│   ├── feedback.py
│   ├── analytics.py
│   └── __init__.py
├── data/
│   ├── uploaded_docs/
│   ├── sample_financial_docs/
│   └── logs/
├── scripts/
│   └── create_sample_docs.py
├── reports/
├── evaluation/
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Supported File Types

The application supports the following financial document formats:

* PDF
* Word documents: `.docx`
* CSV files
* Excel files: `.xlsx`, `.xls`

## Setup Instructions

Create and activate the conda environment:

```bash
conda create -n ragassistant python=3.11 -y
conda activate ragassistant
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root folder:

```env
GOOGLE_API_KEY=your_google_ai_studio_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

The `.env` file should not be uploaded to GitHub.

## Create Sample Financial Documents

This project includes a script that creates sample financial documents for testing.

Run:

```bash
python scripts/create_sample_docs.py
```

This creates sample files in:

```bash
data/sample_financial_docs/
```

The sample documents include:

* Quarterly financial report PDF
* Financial risk policy Word document
* Loan performance CSV file
* Investment portfolio Excel file

## Build the Vector Database

Run:

```bash
python -m src.ingest
```

This reads the sample financial documents, creates text embeddings, and stores them in a local ChromaDB vector database.

## Run the Main Application

Run:

```bash
streamlit run app.py
```

The main application allows users to:

* Upload financial documents
* Select document collections
* Ask financial questions
* Receive AI-generated answers
* View source citations
* Give Helpful or Not Helpful feedback
* See conversation history

Example questions:

```text
What was the Q2 revenue?
Which loan has high default risk?
When is liquidity risk considered high?
What was the Q2 operating margin?
```

## Run the Admin Dashboard

Run:

```bash
streamlit run admin_dashboard.py
```

The admin dashboard shows:

* Number of uploaded documents
* Number of user questions
* Average response time
* Most frequently asked topics
* Helpful vs Not Helpful feedback statistics
* Question logs
* Feedback logs

## Source Citations

The assistant returns citations with each answer. The citation shows where the retrieved information came from.

Examples:

```text
quarterly_financial_report.pdf, page 1
financial_risk_policy.docx, paragraph chunk 0
loan_performance.csv, row 4
investment_portfolio_summary.xlsx, sheet Holdings, row 1
```

## Feedback Feature

Users can mark answers as:

* Helpful
* Not Helpful

The feedback is saved locally in:

```bash
data/logs/feedback.csv
```

Question logs are saved in:

```bash
data/logs/questions.csv
```

These logs are used by the admin dashboard.

## Limitations

This is a prototype and not a production system. Current limitations include:

* The system uses sample financial documents, not real confidential company data.
* Citations show document name and section, but not detailed paragraph-level highlighting.
* The retrieval method is simple and may return some less relevant sources.
* There is no user authentication or role-based access control yet.
* The app stores logs locally instead of using a production database.
* Important financial decisions should still be reviewed by a human.

## Future Improvements

Future improvements could include:

* User login and role-based access
* Better document management
* More detailed citation highlighting
* Retrieval accuracy metrics
* Automated testing
* Performance benchmarking
* Cloud database integration
* Support for larger document collections
* Exportable reports
* More advanced topic analytics

## Notes

This project is designed as a learning prototype for enterprise AI applications in financial services. It demonstrates how document upload, retrieval, AI-generated answers, citations, feedback, and admin analytics can work together in a practical RAG system.
