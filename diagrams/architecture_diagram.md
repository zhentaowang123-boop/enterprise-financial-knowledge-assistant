# Architecture Diagram

```mermaid
flowchart TD

    A[User] --> B[Streamlit Main App]

    B --> C[Role-Based Access Control]
    C --> D{User Role}

    D --> D1[Administrator]
    D --> D2[Compliance Officer]
    D --> D3[Financial Advisor]
    D --> D4[Read-only User]

    B --> E[Document Upload Module]
    E --> F[PDF / Word / CSV / Excel Files]
    F --> G[Document Loader]
    G --> H[Text Chunks + Metadata]

    H --> I[Embedding Model]
    I --> J[ChromaDB Vector Database]

    B --> K[User Question]
    K --> L[Question Embedding]
    L --> J

    J --> M[Retrieved Source Passages]
    M --> N[Governance Layer]

    N --> N1[Document Version]
    N --> N2[Document Source]
    N --> N3[Ingestion Date]
    N --> N4[Confidence Score]
    N --> N5[Source Passage]

    M --> O[Gemini API]
    O --> P[AI Answer with Citations]

    P --> B
    P --> Q[Feedback Module]
    Q --> R[Helpful / Not Helpful Logs]

    P --> S[Audit Logger]
    S --> T[Audit Log CSV]

    T --> U[AI Governance & Compliance Dashboard]
    R --> U
    J --> U

    U --> V[Document Metrics]
    U --> W[Question Metrics]
    U --> X[Response Confidence]
    U --> Y[Retrieval Success Rate]
    U --> Z[User Role Activity]
```

## System Flow Summary

The user interacts with the Streamlit application. The system first checks the selected user role and applies role-based permissions. Users with upload permission can upload financial documents in PDF, Word, CSV, or Excel format.

Uploaded documents are processed by the document loader. The system extracts text, splits it into chunks, and stores metadata such as file name, document type, section, ingestion date, and document version. The text chunks are converted into embeddings and stored in ChromaDB.

When a user asks a question, the question is converted into an embedding. ChromaDB retrieves the most relevant source passages. The governance layer adds traceability information, including confidence scores, document version, document source, ingestion date, and source passages.

The retrieved passages are sent to Gemini API to generate an answer. The answer is returned with citations. The system also saves feedback and audit logs. The admin dashboard uses these logs to show document metrics, question activity, response confidence, retrieval success rate, and user role activity.

```
```
