from pathlib import Path
import shutil

import streamlit as st

from src.audit_logger import save_audit_log
from src.ingest import ingest_single_file
from src.rag_assistant import answer_question
from src.feedback import save_feedback, save_question_log
from src.auth import (
    get_roles,
    get_permissions,
    get_role_description,
    has_permission
)


UPLOAD_DIR = Path("data/uploaded_docs")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


st.set_page_config(
    page_title="Enterprise AI Governance & Compliance Assistant",
    layout="wide"
)


st.title("Enterprise AI Governance & Compliance Assistant")
st.write(
    "A RAG-based financial knowledge assistant with role-based access, "
    "source citations, feedback, and governance features."
)


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# -----------------------------
# User Role Selection
# -----------------------------
st.sidebar.header("User Access Control")

selected_role = st.sidebar.selectbox(
    "Select User Role",
    get_roles()
)

permissions = get_permissions(selected_role)

st.sidebar.info(get_role_description(selected_role))

with st.sidebar.expander("Role Permissions"):
    st.write(f"Upload documents: {permissions['can_upload_documents']}")
    st.write(f"Ask questions: {permissions['can_ask_questions']}")
    st.write(f"View governance info: {permissions['can_view_governance_info']}")
    st.write(f"View audit dashboard: {permissions['can_view_audit_dashboard']}")


# -----------------------------
# Document Upload
# -----------------------------
st.sidebar.header("Document Upload")

collection_name = st.sidebar.selectbox(
    "Choose a document collection",
    [
        "financial_reports",
        "risk_management",
        "loan_data",
        "investment_portfolios",
        "compliance_documents"
    ]
)

if has_permission(selected_role, "can_upload_documents"):
    uploaded_files = st.sidebar.file_uploader(
        "Upload financial documents",
        type=["pdf", "docx", "csv", "xlsx", "xls"],
        accept_multiple_files=True
    )

    if st.sidebar.button("Upload and Index Documents"):
        if not uploaded_files:
            st.sidebar.warning("Please upload at least one document.")
        else:
            with st.spinner("Uploading and indexing documents..."):
                total_chunks = 0

                for uploaded_file in uploaded_files:
                    file_path = UPLOAD_DIR / uploaded_file.name

                    with open(file_path, "wb") as f:
                        shutil.copyfileobj(uploaded_file, f)

                    result = ingest_single_file(
                        file_path=file_path,
                        collection_name=collection_name
                    )

                    total_chunks += result.get("chunks_stored", 0)

                st.sidebar.success(
                    f"Uploaded and indexed {len(uploaded_files)} file(s). "
                    f"Stored {total_chunks} chunks."
                )
else:
    st.sidebar.warning(
        "Your current role does not have permission to upload documents."
    )


# -----------------------------
# Question Answering
# -----------------------------
st.subheader("Ask Questions")

if has_permission(selected_role, "can_ask_questions"):
    question = st.text_input(
        "Ask a question about the uploaded financial documents:",
        placeholder="Example: What was the Q2 revenue?"
    )

    ask_button = st.button("Ask")

    if ask_button and question:
        with st.spinner("Searching documents and generating answer..."):
            result = answer_question(
                question=question,
                collection_name=collection_name
            )

            result["user_role"] = selected_role

            st.session_state.last_result = result
            st.session_state.chat_history.append(result)

            sources_text = "; ".join(
                [source.get("citation", "") for source in result.get("sources", [])]
            )

            save_question_log(
                question=result["question"],
                answer=result["answer"],
                sources=sources_text,
                response_time=result["response_time_seconds"]
            )

            save_audit_log(
                user_role=selected_role,
                question=result["question"],
                answer=result["answer"],
                sources=result["sources"],
                response_confidence=result.get("response_confidence", 0),
                response_time=result["response_time_seconds"]
            )
else:
    st.error("Your current role does not have permission to ask questions.")


# -----------------------------
# Display Answer
# -----------------------------
if st.session_state.last_result:
    result = st.session_state.last_result

    st.markdown("### Answer")
    st.write(result["answer"])

    response_confidence = result.get("response_confidence", 0)

    try:
        response_confidence_display = f"{float(response_confidence):.3f}"
    except Exception:
        response_confidence_display = str(response_confidence)

    st.metric("Response Confidence", response_confidence_display)

    st.markdown("### Source Citations")

    for source in result.get("sources", []):
        confidence_score = source.get("confidence_score", "N/A")

        try:
            confidence_display = f"{float(confidence_score):.3f}"
        except Exception:
            confidence_display = str(confidence_score)

        st.write(
            f"**Source {source.get('source_number', '')}**: "
            f"{source.get('citation', '')} "
            f" | Confidence: {confidence_display}"
        )

    if has_permission(selected_role, "can_view_governance_info"):
        with st.expander("Governance / Retrieval Details"):
            st.write(f"User role: {result.get('user_role', selected_role)}")
            st.write(f"Collection: {result.get('collection', collection_name)}")
            st.write(
                f"Response time: "
                f"{result.get('response_time_seconds', 0)} seconds"
            )
            st.write(
                f"Overall response confidence: "
                f"{response_confidence_display}"
            )

            for source in result.get("sources", []):
                st.write("---")
                st.write(f"Source {source.get('source_number', '')}")

                st.write(f"File name: {source.get('file_name', 'N/A')}")
                st.write(f"File type: {source.get('file_type', 'N/A')}")
                st.write(f"Section: {source.get('section', 'N/A')}")
                st.write(f"Retrieval distance: {source.get('distance', 'N/A')}")
                st.write(f"Confidence score: {source.get('confidence_score', 'N/A')}")
                st.write(f"Document version: {source.get('document_version', 'N/A')}")
                st.write(f"Document source: {source.get('document_source', 'N/A')}")
                st.write(f"Ingestion date: {source.get('ingestion_date', 'N/A')}")

                source_passage = source.get("source_passage", "")

                if source_passage:
                    st.write("Source passage:")
                    st.text_area(
                        label=f"Source Passage {source.get('source_number', '')}",
                        value=source_passage,
                        height=160,
                        disabled=True
                    )

    st.markdown("### Feedback")

    col1, col2 = st.columns(2)

    sources_text = "; ".join(
        [source.get("citation", "") for source in result.get("sources", [])]
    )

    with col1:
        if st.button("Helpful"):
            save_feedback(
                question=result["question"],
                answer=result["answer"],
                sources=sources_text,
                feedback="Helpful",
                response_time=result["response_time_seconds"]
            )
            st.success("Feedback saved: Helpful")

    with col2:
        if st.button("Not Helpful"):
            save_feedback(
                question=result["question"],
                answer=result["answer"],
                sources=sources_text,
                feedback="Not Helpful",
                response_time=result["response_time_seconds"]
            )
            st.warning("Feedback saved: Not Helpful")


# -----------------------------
# Conversation History
# -----------------------------
st.markdown("---")
st.subheader("Conversation History")

if st.session_state.chat_history:
    for i, item in enumerate(st.session_state.chat_history, start=1):
        with st.expander(f"Question {i}: {item['question']}"):
            st.write("**User role:**")
            st.write(item.get("user_role", "Unknown"))

            st.write("**Answer:**")
            st.write(item["answer"])

            st.write("**Response confidence:**")
            st.write(item.get("response_confidence", "N/A"))

            st.write("**Sources:**")
            for source in item.get("sources", []):
                st.write(
                    f"- {source.get('citation', '')} "
                    f"| Confidence: {source.get('confidence_score', 'N/A')}"
                )

            st.write(
                f"**Response time:** "
                f"{item.get('response_time_seconds', 0)} seconds"
            )
else:
    st.info("No questions asked yet.")