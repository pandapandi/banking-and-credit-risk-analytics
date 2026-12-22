import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"

# Page configuration
st.set_page_config(
    page_title="Credit Risk Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("Credit Risk Analytics Dashboard")
st.markdown(
    "Machine Learning-Based Credit Default Prediction "
    "and Expected Credit Loss Analysis"
)

@st.cache_resource
def load_model():
    return joblib.load(
        MODEL_DIR / "credit_risk_model.pkl"
    )


@st.cache_data
def load_ecl_data():
    return pd.read_csv(
        DATA_DIR / "test_portfolio_ecl.csv"
    )


model = load_model()
ecl_df = load_ecl_data()

st.header("Portfolio Overview")

total_customers = len(ecl_df)
total_ead = ecl_df["EAD"].sum()
total_ecl = ecl_df["ECL"].sum()
average_pd = ecl_df["PD"].mean()

portfolio_ecl_rate = (
    total_ecl / total_ead if total_ead > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Total Exposure",
    f"₹{total_ead:,.0f}"
)

col3.metric(
    "Expected Credit Loss",
    f"₹{total_ecl:,.0f}"
)

col4.metric(
    "Average PD",
    f"{average_pd:.2%}"
)

st.metric(
    "Portfolio ECL Rate",
    f"{portfolio_ecl_rate:.2%}"
)


st.divider()

st.header("Portfolio Risk Analysis")

# Default probability distribution
fig_pd = px.histogram(
    ecl_df,
    x="PD",
    nbins=30,
    title="Distribution of Predicted Default Probabilities",
    labels={"PD": "Probability of Default"},
)

st.plotly_chart(fig_pd, use_container_width=True)


# Customer risk segmentation

def assign_risk_category(pd_value):
    if pd_value < 0.10:
        return "Low Risk"
    elif pd_value < 0.30:
        return "Medium Risk"
    else:
        return "High Risk"


ecl_df["Risk_Category"] = ecl_df["PD"].apply(
    assign_risk_category
)

st.subheader("Customer Distribution by Risk Category")

risk_counts = (
    ecl_df["Risk_Category"]
    .value_counts()
    .reindex(["Low Risk", "Medium Risk", "High Risk"])
    .reset_index()
)

risk_counts.columns = ["Risk Category", "Customers"]

fig_risk = px.pie(
    risk_counts,
    names="Risk Category",
    values="Customers",
    hole=0.45,
    title="Portfolio Risk Segmentation"
)

st.plotly_chart(fig_risk, use_container_width=True)

st.subheader("Expected Credit Loss by Risk Category")

risk_summary = (
    ecl_df.groupby("Risk_Category")
    .agg(
        Customers=("PD", "count"),
        Total_EAD=("EAD", "sum"),
        Total_ECL=("ECL", "sum"),
        Average_PD=("PD", "mean")
    )
    .reindex(["Low Risk", "Medium Risk", "High Risk"])
    .reset_index()
)

fig_ecl = px.bar(
    risk_summary,
    x="Risk_Category",
    y="Total_ECL",
    color="Risk_Category",
    title="Expected Credit Loss Across Risk Categories",
    labels={
        "Risk_Category": "Risk Category",
        "Total_ECL": "Expected Credit Loss"
    },
    text_auto=",.0f"
)

st.plotly_chart(fig_ecl, use_container_width=True)

st.dataframe(
    risk_summary.style.format({
        "Total_EAD": "₹{:,.2f}",
        "Total_ECL": "₹{:,.2f}",
        "Average_PD": "{:.2%}"
    }),
    use_container_width=True
)


st.divider()
st.header("Model Performance Comparison")

model_results = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "Gradient Boosting"
    ],
    "Accuracy": [0.820917, 0.818167, 0.821125, 0.821292],
    "Precision": [0.679493, 0.673779, 0.677718, 0.675866],
    "Recall": [0.361086, 0.348466, 0.365417, 0.369752],
    "F1 Score": [0.471414, 0.458331, 0.474744, 0.477895],
    "ROC-AUC": [0.771058, 0.766672, 0.782240, 0.777810],
    "PR-AUC": [0.543829, 0.517570, 0.556958, 0.550165]
})


st.subheader("Cross-Validation Results")

st.caption("Five-fold stratified cross-validation · Round 2")

st.dataframe(
    model_results.style.format({
        "Accuracy": "{:.2%}",
        "Precision": "{:.2%}",
        "Recall": "{:.2%}",
        "F1 Score": "{:.4f}",
        "ROC-AUC": "{:.4f}",
        "PR-AUC": "{:.4f}"
    }),
    use_container_width=True,
    hide_index=True
)


st.subheader("Precision, Recall and F1 Comparison")

metric_data = model_results.melt(
    id_vars="Model",
    value_vars=["Precision", "Recall", "F1 Score"],
    var_name="Metric",
    value_name="Score"
)

fig_metrics = px.bar(
    metric_data,
    x="Model",
    y="Score",
    color="Metric",
    barmode="group",
    title="Classification Performance by Model",
    range_y=[0, 1]
)

st.plotly_chart(fig_metrics, use_container_width=True)

st.subheader("Model Ranking: ROC-AUC and PR-AUC")

auc_data = model_results.melt(
    id_vars="Model",
    value_vars=["ROC-AUC", "PR-AUC"],
    var_name="Metric",
    value_name="Score"
)

fig_auc = px.bar(
    auc_data,
    x="Model",
    y="Score",
    color="Metric",
    barmode="group",
    title="ROC-AUC vs PR-AUC",
    range_y=[0, 1]
)

st.plotly_chart(fig_auc, use_container_width=True)

best_f1_model = model_results.loc[
    model_results["F1 Score"].idxmax()
]

best_pr_model = model_results.loc[
    model_results["PR-AUC"].idxmax()
]

col1, col2 = st.columns(2)

col1.metric(
    "Best F1 Model",
    best_f1_model["Model"],
    f'{best_f1_model["F1 Score"]:.4f}'
)

col2.metric(
    "Best PR-AUC Model",
    best_pr_model["Model"],
    f'{best_pr_model["PR-AUC"]:.4f}'
)

st.divider()
st.header("Individual Customer Risk Prediction")

st.markdown(
    "Enter customer financial and repayment details "
    "to estimate their probability of default and expected credit loss."
)

with st.form("customer_prediction_form"):

    st.subheader("Customer Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        limit_bal = st.number_input(
            "Credit Limit",
            min_value=0,
            value=50000,
            step=10000
        )

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=30
        )

        sex = st.selectbox(
            "Sex",
            [1, 2],
            format_func=lambda x: "Male" if x == 1 else "Female"
        )

        education = st.selectbox(
            "Education Code",
            [0, 1, 2, 3, 4, 5, 6],
            index=2
        )

        marriage = st.selectbox(
            "Marriage Code",
            [0, 1, 2, 3],
            index=1
        )

    with col2:
        st.markdown("**Repayment Status**")

        pay_columns = [
            "PAY_0", "PAY_2", "PAY_3",
            "PAY_4", "PAY_5", "PAY_6"
        ]

        pay_values = {}

        for col in pay_columns:
            pay_values[col] = st.selectbox(
                col,
                [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8],
                index=2
            )

    with col3:
        st.markdown("**Bill Amounts**")

        bill_values = {}

        for i in range(1, 7):
            bill_values[f"BILL_AMT{i}"] = st.number_input(
                f"Bill Amount {i}",
                value=5000,
                step=1000,
                key=f"bill_{i}"
            )

    st.markdown("**Previous Payment Amounts**")

    pay_amount_cols = st.columns(3)

    payment_values = {}

    for i in range(1, 7):
        with pay_amount_cols[(i - 1) % 3]:
            payment_values[f"PAY_AMT{i}"] = st.number_input(
                f"Payment Amount {i}",
                min_value=0,
                value=2000,
                step=500,
                key=f"payment_{i}"
            )

    predict_button = st.form_submit_button(
        "Predict Credit Risk",
        use_container_width=True
    )
        
    if predict_button:

        customer_data = {
            "LIMIT_BAL": limit_bal,
            "AGE": age,
            "SEX": sex,
            "EDUCATION": education,
            "MARRIAGE": marriage,
            **pay_values,
            **bill_values,
            **payment_values
        }

        customer_df = pd.DataFrame(customer_data)
        

        # Recreate engineered features
        pay_status_cols = [
            "PAY_0", "PAY_2", "PAY_3",
            "PAY_4", "PAY_5", "PAY_6"
        ]

    customer_df["MAX_PAY_STATUS"] = (
        customer_df[pay_status_cols].max(axis=1)
    )

    customer_df["AVG_PAY_STATUS"] = (
        customer_df[pay_status_cols].mean(axis=1)
    )

    customer_df["DELAYED_MONTHS"] = (
        customer_df[pay_status_cols].gt(0).sum(axis=1)
    )

    customer_df["PAY_STATUS_CHANGE"] = (
        customer_df["PAY_0"] - customer_df["PAY_6"]
    )
    
        # Predict probability of default
    pd_value = model.predict_proba(customer_df)[0, 1]

    # Classification threshold
    threshold = 0.30

    prediction = int(pd_value >= threshold)

    # Risk category
    if pd_value < 0.10:
        risk_category = "Low Risk"
    elif pd_value < 0.30:
        risk_category = "Medium Risk"
    else:
        risk_category = "High Risk"

    # Simplified ECL calculation
    lgd = 0.60
    ead = max(bill_values["BILL_AMT1"], 0)
    ecl = pd_value * lgd * ead

    # Display results
    st.divider()
    st.subheader("Customer Risk Assessment")

    col1, col2, col3 = st.columns(3)

    col1.metric("Probability of Default", f"{pd_value:.2%}")
    col2.metric("Risk Category", risk_category)
    col3.metric(
        "Classification",
        "Potential Default" if prediction == 1 else "No Default Flag"
    )

    st.subheader("Expected Credit Loss")

    col1, col2, col3 = st.columns(3)

    col1.metric("Estimated EAD", f"₹{ead:,.2f}")
    col2.metric("Assumed LGD", f"{lgd:.0%}")
    col3.metric("Estimated ECL", f"₹{ecl:,.2f}")