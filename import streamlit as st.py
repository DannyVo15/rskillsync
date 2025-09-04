import streamlit as st
import plotly.express as px


# Page setup
st.set_page_config(page_title="Rowdy Skillsync -Welcome",
                   page_icon="", layout="widte")


# ===Brand CSS (reuse MSU Denver look) ===
st.markdown("""
<style>
.block-container { padding-top: 1.25rem; padding-bottom: 2rem; }

/* Header */
.rs-header{
  padding:14px 18px; border-radius:14px; background:#0033A0; color:#fff;
  display:flex; align-items:center; gap:12px; border:1px solid #0c265a;
}
.rs-badge{
  background:#BA0C2F; color:#fff; padding:4px 10px; border-radius:12px;
  font-size:14px; font-weight:700;
}

/* Cards */
.rs-card{
  background:#fff; border:1px solid #E5E7EB; border-radius:14px; padding:16px;
  box-shadow:0 1px 6px rgba(0,0,0,0.05);
}
.rs-kpi-label{ font-size:12px; color:#6C757D; margin-bottom:4px; }
.rs-kpi-value{ font-size:20px; font-weight:700; color:#041E42; }

/* Buttons (also styles any download buttons) */
.stButton > button, .stDownloadButton > button{
  background:#BA0C2F; color:#fff; border:1px solid #a10a29;
  border-radius:12px; padding:8px 14px; font-weight:600;
}
.stButton > button:hover, .stDownloadButton > button:hover{ filter:brightness(0.95); }
</style>
""", unsafe_allow_html=True)

# Optional plotly defaults
px.defaults.template = "plotly_white"

# ===== Header =====
st.markdown(
    '<div class="rs-header">'
    '<span class="rs-badge">MSU DENVER</span>'
    '<div style="font-weight:700; font-size:18px;">ROWDY_SKILLSYNC — Welcome</div>'
    '</div>',
    unsafe_allow_html=True
)
st.write("")

# ===== Hero / Overview =====
st.subheader("Welcome 👋")
st.markdown(
    "Rowdy Skillsync helps you explore **job postings**, discover **in-demand skills**, "
    "and compare **salary ranges** across locations. Use the **sidebar navigation** in the main app "
    "to jump to the **Dashboard**, **Jobs**, or **Skills**."
)

# Quick tiles
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        '<div class="rs-card"><div class="rs-kpi-label">Start here</div>'
        '<div class="rs-kpi-value">Dashboard</div>'
        '<div>KPIs, postings table, and Top Skills in one view.</div></div>',
        unsafe_allow_html=True
    )
with c2:
    st.markdown(
        '<div class="rs-card"><div class="rs-kpi-label">Deep dive</div>'
        '<div class="rs-kpi-value">Jobs</div>'
        '<div>Filter results and export CSV for analysis.</div></div>',
        unsafe_allow_html=True
    )
with c3:
    st.markdown(
        '<div class="rs-card"><div class="rs-kpi-label">Trends</div>'
        '<div class="rs-kpi-value">Skills</div>'
        '<div>See most frequent skills across filtered postings.</div></div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# ===== Project Links =====
st.subheader("Project Links")
st.markdown(
    "- **GitHub:** https://github.com/RowdySkillsync/rskillsync  \n"
    "- **Jira Board:** https://rskillsync.atlassian.net/jira/software/projects/SCRUM/boards/1"
)

# ===== Next Steps =====
st.subheader("Next Steps")
st.markdown(
    "- Replace sample data with SQLite and an ETL script.\n"
    "- Add salary distribution chart on the Dashboard.\n"
    "- Add an AI Summary card (skills to learn next)."
)

st.caption("© 2025 RowdySkillsync — Welcome")
