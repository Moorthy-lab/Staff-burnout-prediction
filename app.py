
import streamlit as st
import pandas as pd
import joblib
from questions import questions
from issue_map import ISSUE_QUESTIONS

st.title("Employee Burnout Risk Predictor")

model = joblib.load("model.pkl")

issue = st.selectbox("Select Issue Type", ISSUE_QUESTIONS.keys())

responses = {}

st.subheader(issue)

for qid in ISSUE_QUESTIONS[issue]:
    q = questions[qid]
    ans = st.radio(q["text"], q["answers"], key=qid)
    responses[qid] = q["answers"].index(ans) + 1

if st.button("Predict"):
    # Fill full Q1–Q52 with neutral (2)
    full_input = {f"Q{i}": 2 for i in range(1, 53)}
    full_input.update(responses)

    df = pd.DataFrame([full_input])

    prediction = model.predict(df)[0]

    avg = sum(responses.values()) / len(responses)
    percent = ((avg - 1) / 3) * 100

    risk = "Low"
    if percent >= 67:
        risk = "High"
    elif percent >= 34:
        risk = "Medium"

    st.metric("Selected Issue (%)", f"{percent:.1f}%")
    st.subheader(f"Issue Risk: {risk}")
   