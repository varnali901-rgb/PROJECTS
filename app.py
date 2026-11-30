
import streamlit as st
import joblib
import re
import pandas as pd
import plotly.express as px
# -------------------------------
# PAGE CONFIGURATION
# -------------------------------



st.set_page_config(
    page_title="QDA | Question Difficulty Analyzer",
    page_icon="📘",
    layout="wide"
)


st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,600;12..96,700&display=swap');

/* Main background */
.stApp {
    background-color: #858F72;
    color: #41483B;
}

/* Font */
html, body, [class*="css"] {
    font-family: 'Bricolage Grotesque', sans-serif;
}

/* Main headings */
h1, h2, h3 {
    color: #41483B !important;
    font-family: 'Bricolage Grotesque', sans-serif !important;
}

/* QDA logo */
.qda-logo {
    color: #66516F !important;
    -webkit-text-fill-color: #66516F !important;
}
/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #727D62;
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: #F0F0E9;
}

/* Question input */
.stTextArea textarea,
.stTextInput input {
    background-color: #DCE0D3 !important;
    color: #41483B !important;
    border: 1px solid #AAB29D !important;
    border-radius: 14px !important;
    -webkit-text-fill-color: #41483B !important;
}

/* Placeholder text */
.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #747D6D !important;
    -webkit-text-fill-color: #747D6D !important;
}

/* Number inputs */
.stNumberInput input {
    background-color: #DCE0D3 !important;
    color: #30382D !important;
    -webkit-text-fill-color: #30382D !important;
    }

/* Buttons */
.stButton button {
    background: linear-gradient(135deg, #657354, #515F45);
    color: #FFFFFF !important;
    border-radius: 14px;
    border: 1px solid #89947A;
    box-shadow: 0 4px 10px rgba(40, 45, 35, 0.15);
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #DCE0D3;
    padding: 18px;
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(40, 45, 35, 0.12);
}

/* Metric text */
div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #41483B !important;
}

/* General text */
p, label, span {
    color: #41483B;
}
/* Sidebar dataset information */
[data-testid="stSidebar"] [data-testid="stMetricValue"],
[data-testid="stSidebar"] [data-testid="stMetricLabel"] {
    color: #30382D !important;
    -webkit-text-fill-color: #30382D !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #30382D !important;
}

/* Subtitle below the main heading */
.qda-tagline {
    color: #30382D !important;
    font-size: 17px;
    font-weight: 500;
    opacity: 1;
}
</style>
""", unsafe_allow_html=True)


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

st.set_page_config(
    page_title="QDA | Question Difficulty Analyzer",
    page_icon="📘",
    layout="wide"
)


st.markdown("""
    <div style="text-align: center;">
    <span class="qda-logo" style="
    font-size: 3rem;
    font-weight: 700;
    font-family: 'Bricolage Grotesque', sans-serif;
">
        QDA
    </span>
 </div>
    <h3 style="text-align: center;">
        Question Difficulty Analyzer
    </h3>
    <p style="text-align: center; color: #30382D; font-size: 17px; font-weight: 500;">
        An intelligent approach to understanding academic question difficulty.
    </p>
    """,
    unsafe_allow_html=True
)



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


# Distribution of Question Difficulty

fig1 = px.pie(
    difficulty_counts,
    names="Difficulty",
    values="Count",
    title="Distribution of Question Difficulty",
    hole=0.4,
    color_discrete_sequence=[
        "#46563D",
        "#78617D",
        "#B47762",
        "#D1C5A9"
    ]
)

fig1.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        family="Bricolage Grotesque",
        color="#30382D"
    ),
    title_font_color="#30382D",
    legend=dict(font=dict(color="#41483B"))
)

fig1.update_traces(
    textfont=dict(color="#30382D"),
    marker=dict(line=dict(color="#858F72", width=2))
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
    text="Count",
    color="Subject",
    color_discrete_sequence=[
    "#46563D",
    "#78617D",
    "#B47762",
    "#D1C5A9"
]
    )

fig2.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        family="Bricolage Grotesque",
        color="#30382D"
    ),
    title_font_color="#30382D",
    showlegend=False
)

fig2.update_xaxes(
    showgrid=False,
    showline=False,
    tickfont=dict(color="#41483B"),
    title=dict(
        text="Subject",
        font=dict(color="#41483B")
    )
)

fig2.update_yaxes(
    gridcolor="rgba(65,72,59,0.13)",
    zeroline=False,
    tickfont=dict(color="#41483B"),
    title_font=dict(color="#41483B")
)

fig2.update_traces(
    textfont=dict(color="#30382D"),
    marker_line_width=0
)

st.plotly_chart(fig2, use_container_width=True)


# Subject vs difficulty

st.subheader("Subject-wise Difficulty Comparison")

comparison = (
    data.groupby(["subject", "difficulty"])
    .size()
    .reset_index(name="Count")
)

st.write("Subject values:", comparison["subject"].unique().tolist())
fig3 = px.bar(
    comparison,
    x="subject",
    y="Count",
    color="difficulty",
    barmode="group",
    title="Difficulty Levels Across Subjects",
    color_discrete_sequence=[
        "#46563D",
        "#78617D",
        "#B47762",
        "#D1C5A9"
    ]
)
fig3.update_xaxes(
    title_text="Subject",
    title_font=dict(color="#41483B"),
    tickfont=dict(color="#41483B")
)
fig3.update_layout(
    xaxis=dict(
        tickformat=None,
        categoryorder="array",
        categoryarray=["physics", "chemistry", "mathematics", "biology"],
        tickfont=dict(color="#41483B")
    )
)

fig3.update_xaxes(
    tickmode="array",
    tickvals=["physics", "chemistry", "mathematics", "biology"],
    ticktext=["Physics", "Chemistry", "Mathematics", "Biology"]
)
fig3.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        family="Bricolage Grotesque",
        color="#30382D"
    ),
    title_font_color="#30382D",
    legend=dict(font=dict(color="#41483B"))
)

fig3.update_xaxes(
    showgrid=False,
    tickfont=dict(color="#41483B"),
    title_font=dict(color="#41483B")
)

fig3.update_yaxes(
    gridcolor="rgba(65,72,59,0.13)",
    zeroline=False,
    tickfont=dict(color="#41483B"),
    title_font=dict(color="#41483B")
)

fig3.update_traces(
    marker_line_width=0
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "Question Difficulty Analyzer | Version 1.1"
)
