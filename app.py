import streamlit as st
import numpy as np

# Title
st.title("💰 Income Predictor App")
st.write("Predict your estimated income based on age and experience")

# Inputs
age = st.number_input("Enter your age", min_value=18, max_value=70, value=25)
experience = st.number_input("Enter years of experience", min_value=0, max_value=50, value=2)

# Simple prediction model (fake but logical formula)
# You can later replace this with real ML model
def predict_income(age, experience):
    base = 5000
    income = base + (age * 300) + (experience * 1500)
    return income

# Predict button
if st.button("Predict Income"):
    income = predict_income(age, experience)

    st.success(f"Estimated Monthly Income: R {income:,.2f}")

    st.write("### Breakdown")
    st.write(f"Age contribution: R {age * 300:,.2f}")
    st.write(f"Experience contribution: R {experience * 1500:,.2f}")
    st.write(f"Base salary: R 5,000")