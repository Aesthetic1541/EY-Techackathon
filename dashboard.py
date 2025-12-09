import streamlit as st
import pandas as pd
import plotly.express as px
import random
from report_generator import generate_report
from mail_alert_agent import send_alerts

# ----- PAGE CONFIG -----
st.set_page_config(page_title="Provider Dashboard", page_icon="🩺", layout="wide")

st.title("🩺 Provider Data Validation & Dashboard")
st.markdown("An **Agentic AI Prototype** for EY Techathon 6.0 — *Automating Healthcare Provider Data Accuracy*")

# ----- HELPER FUNCTION: VALIDATE DATA -----
@st.cache_data
def validate_data(file_path="providers.csv"):
    df = pd.read_csv(file_path)

    # Add new columns to store results
    df["Phone_Valid"] = df["Phone"].apply(lambda x: "Yes" if x != "000-000-0000" else "No")
    df["License_Valid"] = df["License"].apply(lambda x: "Yes" if pd.notnull(x) and len(str(x)) > 3 else "No")
    df["Address_Valid"] = df["Address"].apply(lambda x: "Yes" if x.lower() != "unknown" else "No")

    # Confidence score (simple average)
    df["Confidence_Score"] = (
        (df["Phone_Valid"].eq("Yes").astype(int)
         + df["License_Valid"].eq("Yes").astype(int)
         + df["Address_Valid"].eq("Yes").astype(int)) / 3
    ) * 100

    return df

# ----- LOAD & VALIDATE DATA -----
df = validate_data("providers.csv")

# ----- FILTERS -----
col_f1, col_f2 = st.columns([2, 1])
with col_f1:
    search_query = st.text_input("🔍 Search by Provider Name", placeholder="Enter provider name...")
with col_f2:
    specialty = st.selectbox("🧩 Filter by Specialty", options=["All"] + sorted(df["Specialty"].unique()))

filtered_df = df.copy()
if search_query:
    filtered_df = filtered_df[filtered_df["Name"].str.contains(search_query, case=False)]
if specialty != "All":
    filtered_df = filtered_df[filtered_df["Specialty"] == specialty]

st.divider()

# ----- KPI METRICS -----
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Providers", len(df))
with col2:
    st.metric("Filtered Providers", len(filtered_df))
with col3:
    st.metric("Average Confidence", f"{filtered_df['Confidence_Score'].mean():.1f}%")

st.divider()

# ----- CHARTS -----
chart_type = st.radio("📊 Select Visualization Type", ["Confidence Distribution", "Validation Status", "Top 10 Providers"], horizontal=True)

if chart_type == "Confidence Distribution":
    fig = px.histogram(
        filtered_df, 
        x="Confidence_Score", 
        nbins=20,
        title="Confidence Score Distribution",
        color_discrete_sequence=['#1f77b4'],
        marginal="box",
        hover_data=filtered_df.columns
    )
    fig.update_layout(xaxis_title="Confidence Score", yaxis_title="Count", template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

elif chart_type == "Validation Status":
    valid = len(filtered_df[filtered_df["Confidence_Score"] >= 80])
    invalid = len(filtered_df[filtered_df["Confidence_Score"] < 80])
    pie_df = pd.DataFrame({
        "Category": ["Valid Providers", "Needs Review"],
        "Count": [valid, invalid]
    })
    fig = px.pie(
        pie_df, 
        names="Category", 
        values="Count", 
        title="Validation Status",
        color="Category",
        color_discrete_map={"Valid Providers": "#28a745", "Needs Review": "#dc3545"},
        hole=0.4
    )
    fig.update_traces(textposition='inside', textinfo='percent+label', pull=[0.05, 0.05])
    st.plotly_chart(fig, use_container_width=True)

else:  # Top 10 Providers
    top_providers = filtered_df.sort_values(by="Confidence_Score", ascending=False).head(10)
    fig = px.bar(
        top_providers, 
        x="Name", 
        y="Confidence_Score", 
        color="Confidence_Score", 
        color_continuous_scale="Blues",
        title="Top 10 Providers by Confidence"
    )
    fig.update_layout(xaxis_title="Provider Name", yaxis_title="Confidence Score")
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ----- TABLE VIEW -----
st.subheader("📋 Provider Data Table")
st.dataframe(filtered_df.head(10), use_container_width=True)

# Download filtered data
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button("📥 Download Filtered Data", data=csv, file_name=f"validated_providers.csv", mime="text/csv")

st.divider()

# ----- ACTION BUTTONS -----
st.subheader("🛠️ Actions")
colA, colB = st.columns(2)
with colA:
    if st.button("📄 Generate PDF Report"):
        generate_report()
        st.success("✅ PDF Report created successfully! Check your project folder.")
with colB:
    if st.button("📧 Send Email Alert"):
        send_alerts()
        st.info("📩 Simulated email alert triggered (check terminal logs).")

st.markdown("---")
st.caption("Developed by Shivani Mishra and Aditya Singh Khagi (Team AlgoWars) — EY Techathon 6.0 | Firstsource Challenge VI")
st.caption("Data is fictional and for demonstration purposes only.")
st.caption("© 2025 EY. All rights reserved.")

