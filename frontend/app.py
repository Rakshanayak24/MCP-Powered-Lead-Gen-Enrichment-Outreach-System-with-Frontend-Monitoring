# frontend/app.py

import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

# =========================================================
# Config
# =========================================================
BASE_URL = "http://127.0.0.1:8000"  # Backend API

st.set_page_config(
    page_title="MCP Lead Gen Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark theme styling
st.markdown(
    """
    <style>
        .stApp {
            background-color: #0e1117;
            color: white;
        }
        div[data-testid="stMetric"] {
            background-color: #161b22;
            padding: 15px;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🚀 MCP Lead Generation Dashboard")

# =========================================================
# Sidebar – Pipeline Actions
# =========================================================
with st.sidebar.expander("📌 Pipeline Actions", expanded=True):

    if st.button("▶ Run Lead Generation"):
        resp = requests.post(
            f"{BASE_URL}/tools/generate_leads",
            json={"count": 200, "seed": 42}
        )
        st.success(resp.json())

    if st.button("⚙️ Run Enrichment"):
        resp = requests.post(f"{BASE_URL}/tools/enrich_leads")
        st.success(resp.json())

    if st.button("✉️ Generate Outreach Messages"):
        resp = requests.post(f"{BASE_URL}/tools/generate_messages")
        st.success(resp.json())

    if st.button("📤 Send Outreach (Dry-Run)"):
        payload = {"dry_run": True, "rate_limit": 10}
        resp = requests.post(
            f"{BASE_URL}/tools/send_outreach",
            json=payload
        )
        st.success(resp.json())

st.sidebar.markdown(
    """
    ℹ️ **All actions are simulated.**  
    No real emails or LinkedIn messages are sent.
    """
)

# =========================================================
# Fetch Metrics (Safe)
# =========================================================
try:
    metrics = requests.get(f"{BASE_URL}/tools/get_metrics").json()
except Exception:
    metrics = {}

# =========================================================
# KPI Metrics
# =========================================================
st.subheader("📊 Pipeline Metrics")

metric_colors = {
    "new": "#4caf50",
    "enriched": "#2196f3",
    "messaged": "#ff9800",
    "sent": "#673ab7",
    "failed": "#f44336"
}

def metric_card(title: str, value: int, color: str):
    st.markdown(
        f"""
        <div style="
            background-color:{color};
            padding:20px;
            border-radius:12px;
            text-align:center;
            font-weight:700;
            font-size:20px;
            color:white;">
            {title}<br>{value}
        </div>
        """,
        unsafe_allow_html=True
    )

cols = st.columns(5)
with cols[0]:
    metric_card("NEW", metrics.get("new", 0), metric_colors["new"])
with cols[1]:
    metric_card("ENRICHED", metrics.get("enriched", 0), metric_colors["enriched"])
with cols[2]:
    metric_card("MESSAGED", metrics.get("messaged", 0), metric_colors["messaged"])
with cols[3]:
    metric_card("SENT", metrics.get("sent", 0), metric_colors["sent"])
with cols[4]:
    metric_card("FAILED", metrics.get("failed", 0), metric_colors["failed"])

# =========================================================
# Success Rate
# =========================================================
sent = metrics.get("sent", 0)
failed = metrics.get("failed", 0)
attempted = sent + failed

success_rate = (sent / attempted * 100) if attempted > 0 else 0

st.metric(
    label="✅ Outreach Success Rate",
    value=f"{success_rate:.1f}%",
    help="Calculated from SENT / (SENT + FAILED)"
)

st.markdown("---")

# =========================================================
# Pipeline Chart
# =========================================================
st.subheader("📈 Pipeline Progress")

statuses = ["new", "enriched", "messaged", "sent", "failed"]
counts = [metrics.get(s, 0) for s in statuses]

fig = go.Figure(
    go.Bar(
        x=[s.upper() for s in statuses],
        y=counts,
        marker_color=[metric_colors[s] for s in statuses],
        text=counts,
        textposition="auto"
    )
)

fig.update_layout(
    title="Lead Pipeline Overview",
    xaxis_title="Pipeline Stage",
    yaxis_title="Count",
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="white"),
    title_font_size=22
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# =========================================================
# Leads Table
# =========================================================
st.subheader("🗂️ Leads Overview")

show_table = st.checkbox("Show full leads table")

if show_table:
    try:
        leads = requests.get(f"{BASE_URL}/tools/get_leads").json()
        df = pd.DataFrame(leads)
    except Exception:
        df = pd.DataFrame()

    if df.empty:
        st.info("No leads available yet. Run lead generation to populate data.")
    else:
        df.columns = df.columns.map(str)

        status_col = next(
            (c for c in df.columns if "status" in c.lower()),
            None
        )

        def status_style(val):
            val = str(val).lower()
            return {
                "new": "background-color:#4caf50;color:white",
                "enriched": "background-color:#2196f3;color:white",
                "messaged": "background-color:#ff9800;color:white",
                "sent": "background-color:#673ab7;color:white",
                "failed": "background-color:#f44336;color:white",
            }.get(val, "")

        if status_col:
            st.dataframe(
                df.style.map(status_style, subset=[status_col]),
                use_container_width=True
            )
        else:
            st.dataframe(df, use_container_width=True)
# ---------------------------
# Download Outreach CSV
# ---------------------------
import os

st.markdown("---")
st.subheader("📁 Download Outreach Logs")

csv_path = "data/outreach_log.csv"
if os.path.exists(csv_path):
    with open(csv_path, "rb") as f:
        st.download_button(
            label="Download Outreach CSV",
            data=f,
            file_name="outreach_log.csv",
            mime="text/csv"
        )
else:
    st.info("No outreach logs yet. Run the 'Send Outreach' step first.")


# =========================================================
# Footer
# =========================================================
st.markdown("---")
st.markdown(
    """
    ℹ️ **Simulation Mode Enabled**  
    This dashboard demonstrates MCP-based orchestration, state tracking,
    and monitoring for outbound lead pipelines. All outreach actions are dry-run.
    """
)

