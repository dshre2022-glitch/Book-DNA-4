if "data" not in st.session_state:
    from utils import load_data
    st.session_state["data"] = load_data()

df = st.session_state.get("uploaded_data", st.session_state["data"])
import streamlit as st
import pandas as pd
from utils import load_data, get_clean

# ── PAGE CONFIG ─────────────────────────────
st.set_page_config(
    page_title="Book DNA Analytics",
    page_icon="📚",
    layout="wide"
)

# ── SIDEBAR ────────────────────────────────
with st.sidebar:
    st.title("📚 Book DNA")
    st.markdown("### Founder Dashboard")
    st.divider()

    st.info("Use the sidebar (top-left) to navigate between pages")

    uploaded_file = st.file_uploader("Upload survey CSV", type=["csv"])

    if uploaded_file:
        st.session_state["uploaded_data"] = pd.read_csv(uploaded_file)

# ── LOAD DATA ──────────────────────────────
if "data" not in st.session_state:
    st.session_state["data"] = load_data()

df = st.session_state.get("uploaded_data", st.session_state["data"])
clean = get_clean(df)

# ── HEADER ─────────────────────────────────
st.title("📚 Book DNA — Founder Analytics Dashboard")
st.markdown("### Descriptive · Clustering · ARM · Predictive · Prescriptive")
st.divider()

# ── KPIs ───────────────────────────────────
col1, col2, col3 = st.columns(3)

col1.metric("Total Users", len(clean))
col2.metric("Avg Spend (Rs)", round(clean["max_single_spend"].mean(), 0))
col3.metric("Will Buy %", round(clean["will_buy"].mean() * 100, 1))

st.divider()

# ── QUICK PREVIEW ──────────────────────────
st.subheader("Dataset Preview")
st.dataframe(clean.head(10), use_container_width=True)

# ── INSIGHT BOX ────────────────────────────
st.success("App is running successfully. Use sidebar to explore analytics 🚀")