import streamlit as st
import pandas as pd
from utils.mock_data import get_sources
import time

st.set_page_config(page_title="Sources | Torus", page_icon="🔌", layout="wide")

st.markdown("# 🔌 Ingestion Hub")
st.markdown("Manage your data connectors and monitor ingestion status.")

# Load data (Persist in Session State)
if "data_sources" not in st.session_state:
    st.session_state.data_sources = get_sources()

df_sources = st.session_state.data_sources.copy()

# Add Visual Status for Display
status_map = {
    "Active": "🟢 Active",
    "Failed": "🔴 Failed",
    "Warning": "🟠 Warning",
    "Pending...": "⏳ Pending"
}
df_sources["status_display"] = df_sources["status"].map(status_map).fillna("❓ Unknown")

# Metric summary
col1, col2, col3 = st.columns(3)
active_count = len(df_sources[df_sources['status'] == 'Active'])
failed_count = len(df_sources[df_sources['status'] == 'Failed'])
warning_count = len(df_sources[df_sources['status'] == 'Warning'])

col1.metric("Active Sources", active_count, border=True)
col2.metric("Failed", failed_count, delta_color="inverse", border=True)
col3.metric("Warnings", warning_count, delta_color="off", border=True)

st.divider()

# Sources List with Selection
st.subheader("Data Sources")

st.caption("Select a source to view details")

# Enhanced Table with Sparklines
event = st.dataframe(
    df_sources,
    column_config={
        "id": "ID",
        "name": "Source Name",
        "type": "Connector",
        "status": None, # Hide raw status
        "status_display": "Status", # Show visual status
        "history_trend": st.column_config.BarChartColumn(
            "Ingestion Trend (5d)",
            help="Recent ingestion success rates",
            y_min=0,
            y_max=100,
        ),
        "last_ingestion": None, # Hide
        "rows": None, # Hide
    },
    use_container_width=True,
    hide_index=True,
    on_select="rerun",
    selection_mode="single-row"
)

# Handle Selection
if len(event.selection.rows) > 0:
    selected_index = event.selection.rows[0]
    selected_source = df_sources.iloc[selected_index]

    st.container(border=False)
    st.subheader(f"{selected_source['name']}")
    st.caption(f"ID: {selected_source['id']} | Type: {selected_source['type']}")
    
    # Status Badge
    status = selected_source['status']
    status_color = "green" if status == "Active" else "red" if status == "Failed" else "orange"
    
    st.metric("Status", f" :{status_color}[{status}]")
    m1, m2, m3 = st.columns(3, vertical_alignment="center")

    m1.metric("Last ingestion", selected_source.get('last_ingestion', 'N/A'))
    m2.metric("Total rows ingested", f"{selected_source.get('rows', 0):,}")


    with m3.popover("Actions", use_container_width=True):
        if status == "Active":
            if st.button("⏸️ Pause ingestion", use_container_width=True, key=f"pause_{selected_source['id']}"):
                st.toast("Pausing ingestion.", icon="⏸️")
                time.sleep(2)
                st.toast("Job paused successfully", icon="✅")
        elif status == "Failed":
            if st.button("🔄 Manual retry", use_container_width=True, key=f"retry_{selected_source['id']}"):
                st.toast("Retry job initiated for current batch.", icon="🚀")
                time.sleep(2)
                st.toast("Job launched correctly", icon="✅")
            if st.button("🚩 Report issue", use_container_width=True, key=f"report_{selected_source['id']}"):
                st.toast("Support ticket #4928 created.", icon="📨")
        elif status == "Warning":
            if st.button("🔍 Run Diagnostics", use_container_width=True, key=f"diag_{selected_source['id']}"):
                st.toast("Diagnostics started. Check Logs tab.", icon="🔍")

    with st.expander("Details"):
        tab1, tab2 = st.tabs(["📋 Schema", "🕒 Ingestion History"])
        
        with tab1:
            st.write("**Discovered Schema (Silver Layer)**")
            # Mock Schema Data
            schema_data = [
                {"Column": "transaction_id", "Type": "STRING", "Description": "Unique identifier for the transaction"},
                {"Column": "customer_id", "Type": "STRING", "Description": "Reference to the customer"},
                {"Column": "amount", "Type": "DECIMAL(10,2)", "Description": "Total transaction value"},
                {"Column": "status", "Type": "STRING", "Description": "Payment status (paid, pending, failed)"},
                {"Column": "timestamp", "Type": "TIMESTAMP", "Description": "UTC timestamp of the event"},
            ]
            st.dataframe(pd.DataFrame(schema_data), hide_index=True, use_container_width=True)
            
        with tab2:
            st.write("**Recent Runs**")
            # Mock History Data
            history_data = [
                {"Run ID": "RUN-10293", "Time": "2023-10-27 10:00:00", "Status": "Success", "Rows": 1500},
                {"Run ID": "RUN-10292", "Time": "2023-10-26 10:00:00", "Status": "Success", "Rows": 1450},
                {"Run ID": "RUN-10291", "Time": "2023-10-25 10:00:00", "Status": "Warning", "Rows": 1200},
                {"Run ID": "RUN-10290", "Time": "2023-10-24 10:00:00", "Status": "Success", "Rows": 1600},
            ]
            st.dataframe(pd.DataFrame(history_data), hide_index=True, use_container_width=True)

st.divider()

# Add New Source Wizard (Dialog)
@st.dialog("Add New Source")
def add_source_dialog():
    st.subheader("Select a Connector")
    
    # Connector Cards
    connectors = [
        {"name": "Analytics 4", "icon": "📊", "desc": "Web traffic & user behavior"},
        {"name": "Salesforce", "icon": "☁️", "desc": "CRM customer data"},
        {"name": "Stripe", "icon": "💳", "desc": "Payments & subscriptions"},
        {"name": "Shopify", "icon": "🛍️", "desc": "E-commerce store data"},
        {"name": "HubSpot", "icon": "🟠", "desc": "Marketing & Sales Hub"},
        {"name": "PostgreSQL", "icon": "🐘", "desc": "Relational database"},
    ]
    

    selected_connector = st.pills(
        "Connectors",
        options=connectors,
        format_func=lambda x: f"{x['icon']} {x['name']}",
        label_visibility="collapsed"
    )

    if selected_connector:
        st.markdown(f"### Configure {selected_connector['icon']} {selected_connector['name']}")
        
        with st.container(border=True):
            name = st.text_input("Source Name", value=f"My {selected_connector['name']}")
            key = st.text_input("API Key / Token", type="password")
            
            c1, c2 = st.columns(2)
            with c1:
                st.number_input("Sync Frequency (Hours)", min_value=1, value=24)
            with c2:
                st.selectbox("Data Region", ["EU (Frankfurt)", "US (East)", "Asia (Tokyo)"])
            if st.button("Test connection"):
                with st.spinner("Wait for it...", show_time=True):
                    time.sleep(3)
                st.success("Connection successful", icon="✅")
    
    

# Add Button
col_add, _ = st.columns([1, 4])
if col_add.button("➕ Add New Source", type="primary", use_container_width=True):
    add_source_dialog()
