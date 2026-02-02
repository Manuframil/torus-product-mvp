import streamlit as st
import pandas as pd
from utils.mock_data import get_sales_data, get_glossary_terms

st.set_page_config(page_title="Data Explorer | Torus", page_icon="💬")

st.markdown("# 💬 Data Explorer")
st.markdown("Ask questions about your data in plain language.")

# Sidebar Settings
with st.sidebar:
    st.header("⚙️ Settings")
    advanced_mode = st.toggle("Advanced Mode (SQL Editor)", value=False)
    st.info("Enable Advanced Mode to write raw SQL queries against the Gold layer.")

# Advanced Mode (SQL Editor) - Moved to top for visibility if enabled
if advanced_mode:
    with st.container(border=True):
        st.subheader("💻 SQL Editor")
        col_sql, col_btn = st.columns([4, 1])
        with col_sql:
            sql_query = st.text_area("Write your SQL query here:", height=100, value="SELECT * FROM silver_sales LIMIT 10", label_visibility="collapsed")
        with col_btn:
             st.write("") # Spacer
             st.write("") # Spacer
             if st.button("Run Query", type="primary"):
                with st.spinner("Executing..."):
                    import time
                    time.sleep(1)
                    st.success("Query executed.")
                    df_sales = get_sales_data()
                    st.session_state.last_sql_result = df_sales
        
        if "last_sql_result" in st.session_state:
            st.dataframe(st.session_state.last_sql_result.head(5), hide_index=True)
            st.caption(f"Previewing top 5 rows")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "data" in message:
            st.dataframe(message["data"])
        if "chart" in message and message["chart"] is not None:
             st.bar_chart(message["data"], x="country", y="amount")


# User input using st.chat_input
if prompt := st.chat_input("Ask a question (e.g., 'Show me sales by country')"):
    # User message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Contextual Definitions Scan
    df_terms = get_glossary_terms()
    found_terms = []
    for index, row in df_terms.iterrows():
        if row['term'].lower() in prompt.lower():
            found_terms.append(f"**{row['term']}**: {row['definition']}")
    
    # Bot response (Mock)
    with st.chat_message("assistant"):
        import time
        with st.spinner("Analyzing data..."):
            time.sleep(1)
            
        # Response Logic
        if "sales" in prompt.lower() or "revenue" in prompt.lower():
            response_text = "Here is the sales data broken down by country and product for the requested period."
            df_sales = get_sales_data()
            
            # 1. Main Text
            st.markdown(response_text)
            
            # 2. Data/Chart
            st.dataframe(df_sales.head(10), hide_index=True)
            st.bar_chart(df_sales.groupby("country")["amount"].sum())
            
            # 3. Transparency
            with st.expander("🔍 SQL & Reasoning"):
                st.code("SELECT country, product, SUM(amount) FROM silver_sales GROUP BY 1, 2 LIMIT 100", language="sql")
            
            # 4. Contextual Tooltips (Integrated)
            if found_terms:
                st.info("📚 **Glossary Definitions:**\n\n" + "\n".join([f"- {t}" for t in found_terms]))

            # Save to history
            st.session_state.messages.append({
                "role": "assistant",
                "content": response_text + ("\n\n>>> **Glossary**: " + ", ".join([t.split(':')[0].replace('*','') for t in found_terms]) if found_terms else ""), # Simplified for history
                "data": df_sales.head(10),
                "chart": True
            })
            
        else:
            response_text = "I can only answer questions about sales data in this MVP. Try asking 'Show me sales data'."
            st.markdown(response_text)
            st.session_state.messages.append({"role": "assistant", "content": response_text})
