import streamlit as st
import pandas as pd
import plotly.express as px

from src.analytics import (
    count_documents,
    load_question_logs,
    load_feedback_logs,
    get_question_count,
    get_average_response_time,
    get_feedback_stats,
    get_frequent_topics
)


st.set_page_config(
    page_title="Admin Dashboard",
    layout="wide"
)


st.title("Admin Dashboard")
st.write("This dashboard summarizes usage and feedback for the Enterprise Financial Knowledge Assistant.")


doc_counts = count_documents()
question_count = get_question_count()
average_response_time = get_average_response_time()
feedback_stats = get_feedback_stats()


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Documents", doc_counts["total_documents"])

with col2:
    st.metric("Uploaded Documents", doc_counts["uploaded_documents"])

with col3:
    st.metric("User Questions", question_count)

with col4:
    st.metric("Avg Response Time", f"{average_response_time}s")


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


st.subheader("Question Logs")

question_logs = load_question_logs()

if not question_logs.empty:
    st.dataframe(question_logs, use_container_width=True)
else:
    st.info("No questions have been logged yet.")


st.subheader("Feedback Logs")

feedback_logs = load_feedback_logs()

if not feedback_logs.empty:
    st.dataframe(feedback_logs, use_container_width=True)
else:
    st.info("No feedback has been logged yet.")