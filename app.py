import streamlit as st
import random
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Prescription Adherence Risk Scorer",
    page_icon="💊",
    layout="wide"
)

# Placeholder Prediction Logic
def predict_adherence_risk(inputs):
    """
    Placeholder function until Random Forest model is finalized.
    Takes patient inputs and returns:
    - Risk Level (Low, Medium, High)
    - Confidence Score (%)
    - Reasoning
    - Suggested Action
    """

    risk_score = 0
    reasons = []

    if inputs["monthly_cost"] > 1500:
        risk_score += 2
        reasons.append("High medication cost")

    if inputs["refill_delay"] > 7:
        risk_score += 2
        reasons.append("Frequent refill delays")

    if inputs["missed_refills"] > 1:
        risk_score += 2
        reasons.append("Multiple missed refills")

    if inputs["followup_gap"] > 30:
        risk_score += 1
        reasons.append("Long follow-up gap")

    if inputs["days_since_last_refill"] > 20:
        risk_score += 1
        reasons.append("Long duration since last refill")

    if risk_score <= 2:
        risk = "Low"
        confidence = random.randint(75, 90)
        action = "Continue routine follow-ups and SMS reminders."
    elif risk_score <= 5:
        risk = "Medium"
        confidence = random.randint(70, 85)
        action = "Schedule medication reminder and pharmacist counseling."
    else:
        risk = "High"
        confidence = random.randint(80, 95)
        action = "Intensive counseling and adherence intervention required."

    return risk, confidence, ", ".join(reasons), action


# Sidebar
st.sidebar.title("💊 Prescription Adherence Tool")

st.sidebar.subheader("📘 About")
st.sidebar.write(
    """
    This clinical decision-support tool helps **Indian doctors**
    identify patients at risk of **missing or stopping prescribed medications**.
    
    The system analyzes **clinical + behavioral indicators**
    to generate an adherence risk score.
    """
)

st.sidebar.subheader("👤 Patient Demographics")
age = st.sidebar.number_input("Age",min_value=0,max_value=120,value=45,step=1)
location = st.sidebar.radio("Location", ["Urban", "Rural"])

# Tabs
tab1, tab2 = st.tabs(["🩺 Patient Risk Assessment", "📊 Population Insights"])

# TAB 1: Patient Risk Assessment
with tab1:
    st.header("Patient Adherence Risk Assessment")

    with st.form("patient_form"):
        col1, col2 = st.columns(2)

        # -------- Clinical Data --------
        with col1:
            st.subheader("Clinical Data")
            chronic_disease = st.selectbox(
                "Chronic Disease",
                ["Yes", "No"]
            )

            disease_type = st.selectbox(
                "Disease Type",
                ["Diabetes", "Hypertension (BP)", "Tuberculosis (TB)", "Cardiac", "Asthma", "Other"]
            )

            num_medicines = st.number_input(
                "Number of Medicines",
                min_value=1,
                max_value=15,
                value=3
            )

            monthly_cost = st.number_input(
                "Monthly Medication Cost (₹)",
                min_value=0,
                step=100,
                value=1200
            )

        # -------- Behavioral Data --------
        with col2:
            st.subheader("Behavioral Data")
            refill_delay = st.number_input(
                "Average Refill Delay (days)",
                min_value=0,
                value=5
            )

            missed_refills = st.number_input(
                "Missed Refill Count",
                min_value=0,
                value=1
            )

            days_since_last_refill = st.number_input(
                "Days Since Last Refill",
                min_value=0,
                value=10
            )

            followup_gap = st.number_input(
                "Follow-up Gap (days)",
                min_value=0,
                value=20
            )

        submitted = st.form_submit_button("🔍 Predict Adherence Risk")

    # -------- Prediction Output --------
    if submitted:
        inputs = {
            "monthly_cost": monthly_cost,
            "refill_delay": refill_delay,
            "missed_refills": missed_refills,
            "followup_gap": followup_gap,
            "days_since_last_refill": days_since_last_refill
        }

        risk, confidence, reasoning, action = predict_adherence_risk(inputs)

        st.divider()
        st.subheader("📌 Risk Assessment Result")

        if risk == "Low":
            st.success(f"🟢 **Low Risk**")
        elif risk == "Medium":
            st.warning(f"🟠 **Medium Risk**")
        else:
            st.error(f"🔴 **High Risk**")

        colA, colB = st.columns(2)
        colA.metric("Risk Level", risk)
        colB.metric("Confidence Score", f"{confidence}%")

        st.subheader("🧠 Reasoning")
        st.write(reasoning if reasoning else "No major risk factors detected.")

        st.subheader("✅ Suggested Action")
        st.info(action)

# TAB 2: Population Insights
with tab2:
    st.header("Population Insights (Study View)")

    st.write(
        "This section provides **aggregate insights** to help hospitals "
        "understand key drivers of medication non-adherence."
    )

    data = pd.DataFrame({
        "Factor": ["Medication Cost", "Refill Delay", "Age"],
        "Impact Score": [45, 35, 20]
    })

    st.bar_chart(data.set_index("Factor"))

    st.caption("Dummy analytics for academic and study purposes.")
