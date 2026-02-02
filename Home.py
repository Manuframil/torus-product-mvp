import streamlit as st

st.set_page_config(
    page_title="Torus Data Platform",
    page_icon="🍩",
    layout="wide",
    initial_sidebar_state="expanded",
)

# MVP: Auto-login as Admin
if "authenticated" not in st.session_state:
    st.session_state.authenticated = True
    st.session_state.u_role = "admin" # Default to admin for MVP
    st.session_state.username = "admin"

# Sidebar Role Switcher (Global for MVP testing)
with st.sidebar:
    st.markdown("### 🔧 Dev Tools")
    new_role = st.selectbox("Current Role", ["admin", "editor", "viewer"], index=["admin", "editor", "viewer"].index(st.session_state.get('u_role', 'admin')))
    if new_role != st.session_state.get('u_role'):
        st.session_state.u_role = new_role
        st.toast(f"Role switched to {new_role}")
        st.rerun()

# Post-Login Content below
# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #4B4B4B;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #6B6B6B;
    }
    .status-active {
        color: green;
        font-weight: bold;
    }
    .status-failed {
        color: red;
        font-weight: bold;
    }
    .status-warning {
        color: orange;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.title("🍩 Torus Data Platform")
st.markdown("### Welcome to your unified data portal.")


# Dashboard Summary (Home Page content)
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Total Active Sources", value="4", delta="1")

with col2:
    st.metric(label="Data Freshness", value="98%", delta="2%")

with col3:
    st.metric(label="Pending Alerts", value="3", delta="2", delta_color="red")

st.markdown("### Recent Activity")
st.text("• [System] Ingestion for 'Salesforce CRM' completed successfully at 09:30 AM.")
st.text("• [Alert] 'Stripe Payments' showing warning status (Latency > 500ms).")
st.text("• [User] Anna created a new report 'Q3 Revenue Analysis'.")