import streamlit as st
import pandas as pd
import plotly.express as px

from src.analytics import (
    count_documents,
    get_all_document_files,
    load_question_logs,
    load_feedback_logs,
    load_audit_logs,
    get_question_count,
    get_average_response_time,
    get_average_confidence,
    get_retrieval_success_rate,
    get_feedback_stats,
    get_frequent_topics,
    get_role_activity
)


st.set_page_config(
    page_title="AI Governance & Compliance Dashboard",
    layout="wide"
)


st.title("AI Governance & Compliance Dashboard")
st.write(
    "This dashboard summarizes document management, retrieval performance, "
    "audit logs, user activity, and AI governance metrics."
)


doc_counts = count_documents()
question_count = get_question_count()
average_response_time = get_average_response_time()
average_confidence = get_average_confidence()
retrieval_success_rate = get_retrieval_success_rate()
feedback_stats = get_feedback_stats()


col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Total Documents", doc_counts["total_documents"])

with col2:
    st.metric("Uploaded Documents", doc_counts["uploaded_documents"])

with col3:
    st.metric("User Questions", question_count)

with col4:
    st.metric("Avg Response Time", f"{average_response_time}s")

with col5:
    st.metric("Retrieval Success Rate", f"{retrieval_success_rate}%")


col6, col7 = st.columns(2)

with col6:
    st.metric("Avg Response Confidence", average_confidence)

with col7:
    st.metric("Sample Documents", doc_counts["sample_documents"])


st.markdown("---")


# -----------------------------
# Document Management
# -----------------------------
st.subheader("Knowledge Management: Documents")

documents_df = get_all_document_files()

if not documents_df.empty:
    st.dataframe(documents_df, use_container_width=True)

    category_counts = (
        documents_df["category"]
        .value_counts()
        .reset_index()
    )
    category_counts.columns = ["category", "count"]

    fig = px.bar(
        category_counts,
        x="category",
        y="count",
        title="Document Categories"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No document files found.")


st.markdown("---")


left_col, right_col = st.columns(2)


with left_col:
    st.subheader("User Feedback Statistics")

    feedback_df = pd.DataFrame(
        {
            "feedback": list(feedback_stats.keys()),
            "count": list(feedback_stats.values())
        }
    )

    if feedback_df["count"].sum() > 0:
        fig = px.pie(
            feedback_df,
            names="feedback",
            values="count",
            title="Helpful vs Not Helpful"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No feedback data available yet.")


with right_col:
    st.subheader("Most Frequently Asked Topics")

    topics_df = get_frequent_topics()

    if not topics_df.empty:
        fig = px.bar(
            topics_df,
            x="topic",
            y="count",
            title="Top Question Topics"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No question data available yet.")


st.markdown("---")


left_col2, right_col2 = st.columns(2)


with left_col2:
    st.subheader("User Role Activity")

    role_df = get_role_activity()

    if not role_df.empty:
        fig = px.bar(
            role_df,
            x="user_role",
            y="count",
            title="Questions by User Role"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No role activity data available yet.")


with right_col2:
    st.subheader("Audit Confidence Summary")

    audit_df = load_audit_logs()

    if not audit_df.empty:
        fig = px.histogram(
            audit_df,
            x="response_confidence",
            title="Response Confidence Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No audit data available yet.")


st.markdown("---")


# -----------------------------
# Logs
# -----------------------------
st.subheader("Audit Logs")

audit_logs = load_audit_logs()

if not audit_logs.empty:
    st.dataframe(audit_logs, use_container_width=True)
else:
    st.info("No audit logs available yet.")


st.subheader("Question Logs")

question_logs = load_question_logs()

if not question_logs.empty:
    st.dataframe(question_logs, use_container_width=True)
else:
    st.info("No question logs available yet.")


st.subheader("Feedback Logs")

feedback_logs = load_feedback_logs()

if not feedback_logs.empty:
    st.dataframe(feedback_logs, use_container_width=True)
else:
    st.info("No feedback logs available yet.")