
# Imports

import streamlit as st          # Streamlit for web app
import pandas as pd             # Pandas for data manipulation
import plotly.express as px     # Plotly for charts


# Page + brand styles

st.set_page_config(page_title="Rowdy Skillsync", layout="wide")

# MSU Denver CSS
st.markdown("""
<style>
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
/* Header */
.rs-header{
  padding:14px 18px; border-radius:14px; background:#0033A0; color:#fff;
  display:flex; align-items:center; gap:12px; border:1px solid #0c265a;
}
.rs-badge{
  background:#BA0C2F; color:#fff; padding:4px 10px; border-radius:12px;
  font-size:14px; font-weight:700; margin-left:4px;
}
/* KPI cards */
.rs-card{ background:#fff; border:1px solid #E5E7EB; border-radius:14px; padding:16px; }
.rs-kpi-label{ font-size:12px; color:#6C757D; margin-bottom:4px; }
.rs-kpi-value{ font-size:26px; font-weight:700; color:#041E42; }
</style>
""", unsafe_allow_html=True)

# Plotly palette (MSU colors)
px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = [
    "#BA0C2F", "#0033A0", "#6C757D", "#041E42", "#94A3B8"]


# Sample data (replace with DB later)

data = [
    {"title": "Data Analyst",   "company": "HealthCore", "location": "Denver, CO",
     "salary_min": 65000, "salary_max":  85000, "skills": "SQL, Python, Tableau"},
    {"title": "Data Scientist", "company": "EcoSense",   "location": "Portland, OR",
     "salary_min": 95000, "salary_max": 130000, "skills": "Python, TensorFlow, SQL"},
    {"title": "BI Developer",   "company": "FinPeak",    "location": "Austin, TX",
     "salary_min": 80000, "salary_max": 110000, "skills": "SQL, Power BI, ETL"},
]
df = pd.DataFrame(data)


# Sidebar: NAV + Filters (nav first)

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to", ["Dashboard", "Jobs", "Skills", "About"])  # <-- nav

st.sidebar.header("Filters")
location = st.sidebar.selectbox(
    "Location", ["All"] + sorted(df["location"].unique().tolist()))
role = st.sidebar.text_input("Role contains", "")
topn = st.sidebar.slider("Top N skills", 5, 20, 10)  # used on Dashboard/Skills

# Apply filters once (shared by all pages)
filtered = df.copy()
if location != "All":
    filtered = filtered[filtered["location"] == location]
if role:
    filtered = filtered[filtered["title"].str.contains(role, case=False)]


# Small render helpers (clean code)

def render_header():
    """Top header bar with MSU Denver branding"""
    st.markdown(
        '<div class="rs-header">'
        '<span class="rs-badge">MSU DENVER</span>'
        '<div style="font-weight:700; font-size:18px;">ROWDY_SKILLSYNC — Job Skills Insight</div>'
        '</div>',
        unsafe_allow_html=True
    )
    st.write("")  # spacer after header


def render_kpis(df_view: pd.DataFrame):
    """Show KPI cards: Postings, Locations, Avg Salary"""
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f'<div class="rs-card"><div class="rs-kpi-label">Total Postings</div>'
            f'<div class="rs-kpi-value">{len(df_view)}</div></div>', unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            f'<div class="rs-card"><div class="rs-kpi-label">Locations</div>'
            f'<div class="rs-kpi-value">{df_view["location"].nunique()}</div></div>', unsafe_allow_html=True
        )
    with c3:
        if not df_view.empty:
            avg_min = int(df_view["salary_min"].mean())
            avg_max = int(df_view["salary_max"].mean())
            val = f"${avg_min:,} – ${avg_max:,}"
        else:
            val = "N/A"
        st.markdown(
            f'<div class="rs-card"><div class="rs-kpi-label">Avg. Salary Range</div>'
            f'<div class="rs-kpi-value">{val}</div></div>', unsafe_allow_html=True
        )




def render_table(df_view: pd.DataFrame):
    """Jobs table"""
    st.subheader("Job Postings")
    st.dataframe(df_view, use_container_width=True)


def render_skills_chart(df_view: pd.DataFrame, topn_val: int = 10):
    """Top-N skills bar chart"""
    st.subheader("Top Skills")
    skills = []
    for s in df_view["skills"]:
        skills.extend([x.strip() for x in s.split(",") if x.strip()])
    if not skills:
        st.info("No skills for current filters.")
        return

    skills_df = pd.DataFrame(skills, columns=["skill"])
    # Build counts with unq\ique, correct column names
    counts = (
        skills_df["skill"]
        .str.title()
        .value_counts()
        .head(topn_val)
        .reset_index(name="count")
        .rename(columns={"index": "skill"})
    )
    fig = px.bar(counts.sort_values("count"),
                 x="count", y="skill",
                 orientation="h",
                 title=f"Top {len(counts)} Skills"
                 )
    st.plotly_chart(fig, use_container_width=True)


render_header()

if page == "Dashboard":
    render_kpis(filtered)
    st.markdown("---")
    left, right = st.columns([1.1, 0.9])
    with left:
        render_table(filtered)
    with right:
        render_skills_chart(filtered, topn_val=topn)

elif page == "Jobs":
    render_kpis(filtered)
    st.markdown("---")

    # Export CSV button goes here
    st.download_button(
        "Export CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="jobs.csv",
        mime="text/csv"
    )

    render_table(filtered)

elif page == "Skills":
    render_kpis(filtered)
    st.markdown("---")
    render_skills_chart(filtered, topn_val=topn)

else:  # About
    st.subheader("About this project")
    st.markdown(
        "- **Goal:** Analyze job postings to surface in-demand skills and salary ranges.\n"
        "- **Stack:** Streamlit, Pandas, Plotly (SQLite later).\n"
        "- **Team:** UI, Data/ETL, Analytics, AI/Reports.\n"
        "- **Next:** Replace sample data with database; add salary viz."
    )
