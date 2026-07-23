from pathlib import Path
import shutil

import streamlit as st

from src.ingest import ingest_single_file
from src.rag_assistant import answer_question
from src.feedback import save_feedback, save_question_log


UPLOAD_DIR = Path("data/uploaded_docs")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


st.set_page_config(
    page_title="Enterprise Financial Knowledge Assistant",
    layout="wide"
)


st.title("Enterprise Financial Knowledge Assistant")
st.write(
    "Upload financial documents, organize them into searchable collections, "
    "and ask questions with source citations."
)


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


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


st.subheader("Ask Questions")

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

        st.session_state.last_result = result
        st.session_state.chat_history.append(result)

        sources_text = "; ".join(
            [source["citation"] for source in result["sources"]]
        )

        save_question_log(
            question=result["question"],
            answer=result["answer"],
            sources=sources_text,
            response_time=result["response_time_seconds"]
        )


if st.session_state.last_result:
    result = st.session_state.last_result

    st.markdown("### Answer")
    st.write(result["answer"])

    st.markdown("### Source Citations")
    for source in result["sources"]:
        st.write(
            f"**Source {source['source_number']}**: "
            f"{source['citation']}"
        )

    st.markdown("### Feedback")

    col1, col2 = st.columns(2)

    sources_text = "; ".join(
        [source["citation"] for source in result["sources"]]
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


st.markdown("---")
st.subheader("Conversation History")

if st.session_state.chat_history:
    for i, item in enumerate(st.session_state.chat_history, start=1):
        with st.expander(f"Question {i}: {item['question']}"):
            st.write("**Answer:**")
            st.write(item["answer"])

            st.write("**Sources:**")
            for source in item["sources"]:
                st.write(f"- {source['citation']}")

            st.write(
                f"**Response time:** "
                f"{item['response_time_seconds']} seconds"
            )
else:
    st.info("No questions asked yet.")