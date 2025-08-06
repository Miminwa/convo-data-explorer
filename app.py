import streamlit as st
import pandas as pd
import altair as alt

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("data/StudentsPerformance.csv")


df = load_data()

st.title("🎓 Conversational Data Explorer")

st.markdown("Ask something about the data (e.g. average math score, chart of reading score by gender):")
query = st.text_input("", key="input")

gender_filter = st.selectbox("Filter by Gender", options=["All", "male", "female"])

if gender_filter != "All":
    filtered_df = df[df['gender'] == gender_filter]
else:
    filtered_df = df

subjects = ["math score", "reading score", "writing score"]

def parse_query(text):
    text = text.lower()
    for subject in subjects:
        if f"average {subject}" in text or f"mean {subject}" in text:
            return ("average", subject)
        if f"chart of {subject} by gender" in text or f"{subject} by gender" in text:
            return ("chart", subject)
    return (None, None)

query_type, subject = parse_query(query)

if query:
    if query_type == "average":
        avg = filtered_df[subject].mean()
        st.success(f"Average {subject} ({gender_filter if gender_filter != 'All' else 'overall'}): {avg:.2f}")
    elif query_type == "chart":
        chart = alt.Chart(filtered_df).mark_bar().encode(
            x='gender',
            y=alt.Y(subject, aggregate='mean'),
            color='gender'
        ).properties(title=f"Average {subject.title()} by Gender")
        st.altair_chart(chart, use_container_width=True)
    else:
        st.error("❌ Sorry, I can’t answer that yet. Try asking about average [subject] score or [subject] by gender.")
