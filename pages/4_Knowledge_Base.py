import streamlit as st
import pandas as pd
from utils.mock_data import get_glossary_terms, get_business_rules

st.set_page_config(page_title="Knowledge Base | Torus", page_icon="📚")

st.markdown("# 📚 Knowledge Base")
st.markdown("Single source of truth for business definitions and rules.")

tab1, tab2 = st.tabs(["📖 Glossary", "🛡️ Business Rules"])

with tab1:
    st.subheader("Business Glossary")
    search_term = st.text_input("🔍 Search terms...", placeholder="e.g. Churn")
    
    df_glossary = get_glossary_terms()
    
    if search_term:
        df_glossary = df_glossary[df_glossary['term'].str.contains(search_term, case=False) | df_glossary['definition'].str.contains(search_term, case=False)]
    
    for index, row in df_glossary.iterrows():
        with st.expander(f"**{row['term']}** ({row['category']})"):
            st.markdown(f"**Definition:** {row['definition']}")
            st.caption(f"Verified by Data Governance Team")

with tab2:
    st.subheader("Data Quality & Business Rules")
    df_rules = get_business_rules()
    
    st.dataframe(
        df_rules,
        column_config={
            "rule_id": "ID",
            "name": "Rule Name",
            "description": "Rule Description",
            "severity": st.column_config.SelectboxColumn(
                "Severity",
                help="The severity of the rule violation",
                width="medium",
                options=[
                    "Critical",
                    "Warning",
                    "Info",
                ],
                required=True,
            )
        },
        use_container_width=True,
        hide_index=True
    )
    
    st.info("ℹ️ Rules are automatically applied during ingestion in the Silver layer.")
