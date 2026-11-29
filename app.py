
import streamlit as st
import joblib
import re
import pandas as pd
import plotly.express as px
# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Question Difficulty Analyzer",
    page_icon="📊",
    layout="wide"
)
# Load question dataset
data = pd.read_csv("questions.csv")
model = joblib.load("difficulty_model.pkl")
st.sidebar.title("Dataset Information")

st.sidebar.metric(
    "Total Questions",
    len(data)
)

st.sidebar.write("Available Subjects:")

st.sidebar.write(
    data["subject"].unique().tolist()
)
# -------------------------------
# APPLICATION TITLE
# -------------------------------

st.title("📊 Question Difficulty Analyzer")

st.write(
    "An intelligent platform that estimates "
    "the complexity of academic questions."
)

st.divider()

# -------------------------------
# DIFFICULTY ANALYSIS FUNCTION
# -------------------------------

def analyze_question(question):
    prediction = model.predict([question])[0]

    return prediction



# -------------------------------
# QUESTION INPUT
# -------------------------------

st.subheader("Analyze a Question")

subject = st.selectbox(
    "Select Subject",
    ["Mathematics", "Physics", "Chemistry", "Biology"]
)

question = st.text_area(
    "Enter your question:",
    placeholder="Type or paste your question here..."
)


# -------------------------------
# ANALYSIS
# -------------------------------

if st.button("Analyze Question", type="primary"):

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        level = analyze_question(question)

        st.divider()

        st.subheader("Analysis Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Estimated Difficulty", level)

        with col2:
            st.metric("Subject", subject)

        st.write("### How was the difficulty predicted?")

        st.info(
            "This prediction was generated using a "
            "Machine Learning model trained on question text."
        )

        
# -------------------------------
# QUESTION EXPLORER
# -------------------------------

st.divider()

st.header("📚 Question Explorer")

st.write(
    "Browse and filter questions from our dataset."
)

# Subject filter
selected_subject = st.selectbox(
    "Filter by Subject",
    ["All Subjects"] + sorted(data["subject"].unique().tolist())
)

# Difficulty filter
difficulty_levels = [
    "All Difficulties",
    "Very Easy",
    "Easy",
    "Moderate",
    "Difficult",
    "Very Difficult"
]

selected_difficulty = st.selectbox(
    "Filter by Difficulty",
    difficulty_levels
)

# Create filtered dataset
filtered_data = data.copy()

if selected_subject != "All Subjects":
    filtered_data = filtered_data[
        filtered_data["subject"] == selected_subject
    ]

if selected_difficulty != "All Difficulties":
    filtered_data = filtered_data[
        filtered_data["difficulty"] == selected_difficulty
    ]

# Display results
st.write(
    f"**Questions found: {len(filtered_data)}**"
)

st.dataframe(
    filtered_data,
    use_container_width=True,
    hide_index=True
)

# -------------------------------
# ANALYTICS DASHBOARD
# -------------------------------

st.divider()

st.header("📊 Analytics Dashboard")

st.write(
    "Explore question distribution and difficulty patterns."
)

# Metric calculations

total_questions = len(data)

total_subjects = data["subject"].nunique()

total_difficulties = data["difficulty"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Questions", total_questions)

with col2:
    st.metric("Total Subjects", total_subjects)

with col3:
    st.metric("Difficulty Categories", total_difficulties)

st.divider()

# Difficulty distribution

st.subheader("Difficulty Distribution")

difficulty_counts = (
    data["difficulty"]
    .value_counts()
    .reset_index()
)

difficulty_counts.columns = ["Difficulty", "Count"]

fig1 = px.pie(
    difficulty_counts,
    names="Difficulty",
    values="Count",
    title="Distribution of Question Difficulty",
    hole=0.4
)

st.plotly_chart(fig1, use_container_width=True)

# Subject distribution

st.subheader("Questions by Subject")

subject_counts = (
    data["subject"]
    .value_counts()
    .reset_index()
)

subject_counts.columns = ["Subject", "Count"]

fig2 = px.bar(
    subject_counts,
    x="Subject",
    y="Count",
    title="Number of Questions per Subject",
    text="Count"
)

st.plotly_chart(fig2, use_container_width=True)

# Subject vs difficulty

st.subheader("Subject-wise Difficulty Comparison")

comparison = (
    data.groupby(["subject", "difficulty"])
    .size()
    .reset_index(name="Count")
)

fig3 = px.bar(
    comparison,
    x="subject",
    y="Count",
    color="difficulty",
    barmode="group",
    title="Difficulty Levels Across Subjects"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "Question Difficulty Analyzer | Version 1.1"
)
