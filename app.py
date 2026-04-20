import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("attrition_model.pkl", "rb"))
columns = pickle.load(open("attrition_columns.pkl", "rb"))

st.set_page_config(page_title="HR Attrition App", layout="centered")

st.title("👨‍💼 Employee Attrition Prediction System")

# Inputs
age = st.slider("Age", 18, 60)
income = st.number_input("Monthly Income")
hours = st.slider("Work Hours per Day", 6, 12)
satisfaction = st.slider("Job Satisfaction (1-5)", 1, 5)
years = st.slider("Years at Company", 0, 20)

overtime = st.selectbox("Overtime", ["Yes", "No"])
department = st.selectbox("Department", ["Sales", "IT", "HR", "Finance"])
jobrole = st.selectbox("Job Role", ["Executive", "Developer", "Manager", "Analyst"])

overtime = 1 if overtime == "Yes" else 0

if st.button("Predict Attrition"):

    input_dict = {
        "Age": age,
        "MonthlyIncome": income,
        "WorkHours": hours,
        "JobSatisfaction": satisfaction,
        "YearsAtCompany": years,
        "OverTime": overtime
    }

    # Fill missing columns
    for col in columns:
        if col not in input_dict:
            input_dict[col] = 0

    # Encode categories
    if f"Department_{department}" in input_dict:
        input_dict[f"Department_{department}"] = 1

    if f"JobRole_{jobrole}" in input_dict:
        input_dict[f"JobRole_{jobrole}"] = 1

    input_df = pd.DataFrame([input_dict])
    input_df = input_df[columns]

    result = model.predict(input_df)[0]

    st.markdown("---")

    if result == 1:
        st.error("⚠️ Employee Likely to Leave")
    else:
        st.success("✅ Employee Likely to Stay")