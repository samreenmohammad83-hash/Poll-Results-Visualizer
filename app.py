import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

st.set_page_config(page_title="Poll Results Dashboard", layout="wide")

st.title("📊 Poll Results Visualizer Dashboard")

# -----------------------------
# LOAD OR CREATE DATA
# -----------------------------
@st.cache_data
def load_data():
    if not os.path.exists("data/poll_data.csv"):
        np.random.seed(42)
        n = 500
        df = pd.DataFrame({
            "Respondent_ID": range(1, n + 1),
            "Age_Group": np.random.choice(["18-25", "26-35", "36-50"], n),
            "Region": np.random.choice(["North", "South", "East", "West"], n),
            "Question": "Which product do you prefer?",
            "Option_Selected": np.random.choice(["Product A", "Product B", "Product C"], n),
            "Date": pd.date_range(start="2024-01-01", periods=n, freq="D")
        })
        os.makedirs("data", exist_ok=True)
        df.to_csv("data/poll_data.csv", index=False)
    else:
        df = pd.read_csv("data/poll_data.csv")
    
    return df

df = load_data()

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("🔍 Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

age_filter = st.sidebar.multiselect(
    "Select Age Group",
    options=df["Age_Group"].unique(),
    default=df["Age_Group"].unique()
)

filtered_df = df[
    (df["Region"].isin(region_filter)) &
    (df["Age_Group"].isin(age_filter))
]

# -----------------------------
# KPI METRICS
# -----------------------------
st.subheader("📌 Key Metrics")

total_responses = len(filtered_df)
top_option = filtered_df["Option_Selected"].mode()[0]

col1, col2 = st.columns(2)
col1.metric("Total Responses", total_responses)
col2.metric("Top Choice", top_option)

# -----------------------------
# VOTE DISTRIBUTION
# -----------------------------
st.subheader("📊 Vote Distribution")

vote_counts = filtered_df["Option_Selected"].value_counts().reset_index()
vote_counts.columns = ["Option", "Votes"]

fig_bar = px.bar(vote_counts, x="Option", y="Votes", color="Option")
st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# PIE CHART
# -----------------------------
st.subheader("🥧 Vote Share")

fig_pie = px.pie(vote_counts, names="Option", values="Votes")
st.plotly_chart(fig_pie, use_container_width=True)

# -----------------------------
# REGION ANALYSIS
# -----------------------------
st.subheader("🌍 Region-wise Analysis")

region_data = pd.crosstab(filtered_df["Region"], filtered_df["Option_Selected"]).reset_index()

fig_region = px.bar(region_data, x="Region", y=region_data.columns[1:], barmode="stack")
st.plotly_chart(fig_region, use_container_width=True)

# -----------------------------
# AGE GROUP ANALYSIS
# -----------------------------
st.subheader("👥 Age Group Analysis")

age_data = pd.crosstab(filtered_df["Age_Group"], filtered_df["Option_Selected"]).reset_index()

fig_age = px.bar(age_data, x="Age_Group", y=age_data.columns[1:], barmode="group")
st.plotly_chart(fig_age, use_container_width=True)

# -----------------------------
# DATA PREVIEW
# -----------------------------
st.subheader("📄 Data Preview")
st.dataframe(filtered_df.head(20))

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("💡 Insights")

top_option = filtered_df["Option_Selected"].value_counts().idxmax()
top_percentage = (filtered_df["Option_Selected"].value_counts(normalize=True).max()) * 100

st.success(f"🏆 Most Preferred Option: {top_option} ({top_percentage:.2f}%)")