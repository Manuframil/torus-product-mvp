import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Admin | Torus", page_icon="🛡️", layout="wide")

st.title("🛡️ Admin & Security")
st.markdown("Manage users, groups, and access policies.")

# RBAC Warning (Soft check for MVP)
if st.session_state.get('u_role') != 'admin':
    st.warning(f"⚠️ You are viewing this page as **{st.session_state.get('u_role')}**. Editing rights are restricted.")
    # In a real app we might stop here, but for MVP/Demo we show the UI in read-only or warning mode
    # st.stop()

tab1, tab2, tab3 = st.tabs(["👥 Users & Groups", "🔑 Entra ID Sync", "📜 Audit Logs"])

with tab1:
    st.subheader("User & Group Management")
    
    col_users, col_groups = st.columns(2)
    
    with col_users:
        st.write("#### 👤 Users")
        # Mock User Data Management
        if "users" not in st.session_state:
            st.session_state.users = [
                {"name": "Alice Admin", "email": "alice@company.com", "role": "Admin", "last_active": "2023-10-27"},
                {"name": "Bob Analyst", "email": "bob@company.com", "role": "Editor", "last_active": "2023-10-26"},
                {"name": "Charlie Viewer", "email": "charlie@company.com", "role": "Viewer", "last_active": "2023-10-25"},
            ]
            
        df_users = pd.DataFrame(st.session_state.users)
        st.dataframe(
            df_users,
            column_config={
                "name": "User Name",
                "role": st.column_config.SelectboxColumn("Role", options=["Admin", "Editor", "Viewer"]),
            },
            hide_index=True,
            use_container_width=True
        )
        
        with st.expander("➕ Add User"):
            with st.form("add_user"):
                n = st.text_input("Name")
                e = st.text_input("Email")
                r = st.selectbox("Role", ["Admin", "Editor", "Viewer"])
                if st.form_submit_button("Add"):
                    st.session_state.users.append({"name": n, "email": e, "role": r, "last_active": "Just now"})
                    st.success("User added")
                    st.rerun()

    with col_groups:
        st.write("#### 👥 Groups")
        # Mock Groups Data
        groups = [
            {"Group": "Finance Team", "Members": 12, "Data Scope": "Financials"},
            {"Group": "Marketing Alpha", "Members": 8, "Data Scope": "Web Traffic"},
            {"Group": "Executive Board", "Members": 5, "Data Scope": "All"},
        ]
        st.dataframe(pd.DataFrame(groups), use_container_width=True, hide_index=True)
        
        with st.expander("➕ Create Group"):
            st.text_input("Group Name")
            if st.button("Create Mock Group"):
                st.success("Group created")

with tab2:
    st.subheader("Azure Active Directory (Entra ID) Integration")
    st.success("✅ Connected to Tenant: `torus-data-prod`")
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Synced Users", "42", delta="3 new")
    c2.metric(" synced Groups", "8")
    c3.metric("Last Sync", "2 mins ago")
    
    if st.button("🔄 Force Sync Now"):
        st.info("Syncing with Entra ID...")

with tab3:
    st.write("Recent administrative actions.")
    logs = [
        {"Time": "2023-10-27 10:15", "User": "admin@torus.com", "Action": "Created Source 'HubSpot'"},
        {"Time": "2023-10-27 09:42", "User": "admin@torus.com", "Action": "Deleted Group 'Legacy Users'"},
        {"Time": "2023-10-26 16:20", "User": "system", "Action": "Auto-sync triggered"},
    ]
    st.table(pd.DataFrame(logs))
