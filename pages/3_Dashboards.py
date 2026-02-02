import streamlit as st
import pandas as pd
import numpy as np
from utils.mock_data import get_glossary_terms

st.set_page_config(page_title="Dashboards | Torus", page_icon="📊", layout="wide")

st.markdown("# 📊 Integrated Dashboards")

# Sidebar filters
with st.sidebar:
    st.header("Dashboard Settings")
    report_type = st.selectbox("Select Report", ["Executive Overview", "Sales Performance"])
    date_range = st.date_input("Date Range", [])

st.info(f"Viewing: **{report_type}**")

# Mock data generation for charts
def get_chart_data():
    dates = pd.date_range(start="2023-01-01", periods=30, freq="D")
    df = pd.DataFrame({
        "Date": dates,
        "Revenue": np.random.randint(1000, 5000, size=30),
        "Users": np.random.randint(10, 100, size=30),
        "Churn": np.random.uniform(0.1, 1.5, size=30)
    })
    return df

data = get_chart_data()

if report_type == "Executive Overview":
    # KPIs
    st.subheader("Key Performance Indicators")
    kpi1, kpi2, kpi3 = st.columns(3)
    
    total_revenue = data["Revenue"].sum()
    avg_users = int(data["Users"].mean())
    avg_churn = data["Churn"].mean()
    
    # Glossary Definitions
    terms_df = get_glossary_terms()
    # Helper to find definition (Case insensitive lookup)
    def get_def(term):
        match = terms_df[terms_df['term'].str.contains(term, case=False)]
        return match.iloc[0]['definition'] if not match.empty else ""

    kpi1.metric("Total Revenue (30d)", f"${total_revenue:,.0f}", "12%", help=get_def("MRR"))
    kpi2.metric("Avg Daily Users", f"{avg_users}", "-5%", help=get_def("Active User"))
    kpi3.metric("Avg Churn Rate", f"{avg_churn:.2f}%", "-0.1%", help=get_def("Churn Rate"))
    
    st.divider()
    
    # Main Charts
    st.subheader("Revenue Trend")
    st.line_chart(data, x="Date", y="Revenue", color="#0068C9")
    
    st.subheader("User Growth vs Churn")
    st.area_chart(data, x="Date", y=["Users", "Churn"], color=["#83C9FF", "#FF2B2B"])

elif report_type == "Sales Performance":
    st.subheader("Sales Breakdown")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.caption("Daily Sales Volume")
        st.bar_chart(data, x="Date", y="Revenue")
        
    with col2:
        st.caption("Sales by Region (Mock)")
        st.dataframe(pd.DataFrame({
            "Region": ["North America", "Europe", "Asia"],
            "Sales": [45000, 32000, 15000],
            "Growth": ["+15%", "+5%", "+22%"]
        }), hide_index=True)
