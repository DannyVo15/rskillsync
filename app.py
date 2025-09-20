# Imports
import streamlit as st          # Streamlit for web app
import pandas as pd             # Pandas for data manipulation
import plotly.express as px     # Plotly for charts
import base64                   # For encoding logo image
from pathlib import Path        # For asset path handling

# Page setup
st.set_page_config(page_title="Rowdy Skillsync", layout="wide")

# Custom CSS (MSU Denver theme)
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

# --- Assets path ---
ASSETS = Path(__file__).parent.parent / "assets"


def image_to_base64(path):
    """Convert image file to Base64 so Streamlit can render it inside HTML"""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def render_header():
    """Top header bar with MSU Denver branding + Roadrunner logo"""
    logo_path = ASSETS / "rowdy.png"   # make sure file exists in frontend/assets/
    if logo_path.exists():
        logo_b64 = image_to_base64(logo_path)
        logo_html = f'<img src="data:image/png;base64,{logo_b64}" width="40" style="border-radius:6px;"/>'
    else:
        logo_html = ""  # fallback if logo not found

    st.markdown(
        f"""
        <div class="rs-header">
            {logo_html}
            <span class="rs-badge">MSU DENVER</span>
            <div style="font-weight:700; font-size:18px;">
                ROWDY_SKILLSYNC — Job Skills Insight
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write("")


# Sample dataset (replace with DB later)
data = [
    {"title": "Data Analyst",   "company": "HealthCore", "location": "Denver, CO",
     "salary_min": 65000, "salary_max":  85000, "skills": "SQL, Python, Tableau"},
    {"title": "Data Scientist", "company": "EcoSense",   "location": "Portland, OR",
     "salary_min": 95000, "salary_max": 130000, "skills": "Python, TensorFlow, SQL"},
    {"title": "BI Developer",   "company": "FinPeak",    "location": "Austin, TX",
     "salary_min": 80000, "salary_max": 110000, "skills": "SQL, Power BI, ETL"},
]
df = pd.DataFrame(data)

# Sidebar: NAV + Filters
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to", ["Nav", "Dashboard", "Jobs", "Skills", "Insights", "AI", "Expo", "About"])

st.sidebar.header("Filters")
location = st.sidebar.selectbox(
    "Location", ["All"] + sorted(df["location"].unique().tolist()))
role = st.sidebar.text_input("Role contains", "")
topn = st.sidebar.slider("Top N skills", 5, 20, 10)

# Apply filters once (shared by all pages)
filtered = df.copy()
if location != "All":
    filtered = filtered[filtered["location"] == location]
if role:
    filtered = filtered[filtered["title"].str.contains(role, case=False)]

# KPI cards


def render_kpis(df_view: pd.DataFrame):
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="rs-card"><div class="rs-kpi-label">Total Postings</div>'
                    f'<div class="rs-kpi-value">{len(df_view)}</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="rs-card"><div class="rs-kpi-label">Locations</div>'
                    f'<div class="rs-kpi-value">{df_view["location"].nunique()}</div></div>', unsafe_allow_html=True)
    with c3:
        if not df_view.empty:
            avg_min = int(df_view["salary_min"].mean())
            avg_max = int(df_view["salary_max"].mean())
            val = f"${avg_min:,} – ${avg_max:,}"
        else:
            val = "N/A"
        st.markdown(f'<div class="rs-card"><div class="rs-kpi-label">Avg. Salary Range</div>'
                    f'<div class="rs-kpi-value">{val}</div></div>', unsafe_allow_html=True)

# Jobs table


def render_table(df_view: pd.DataFrame):
    st.subheader("Job Postings")
    st.dataframe(df_view, use_container_width=True)

# Skills chart


def render_skills_chart(df_view: pd.DataFrame, topn_val: int = 10):
    st.subheader("Top Skills")
    skills = []
    for s in df_view["skills"]:
        skills.extend([x.strip() for x in s.split(",") if x.strip()])
    if not skills:
        st.info("No skills for current filters.")
        return
    skills_df = pd.DataFrame(skills, columns=["skill"])
    counts = (skills_df["skill"].str.title().value_counts().head(
        topn_val).reset_index(name="count").rename(columns={"index": "skill"}))
    fig = px.bar(counts.sort_values("count"), x="count", y="skill",
                 orientation="h", title=f"Top {len(counts)} Skills")
    st.plotly_chart(fig, use_container_width=True)


# --- Pages ---
render_header()

if page == "Nav":
    # Welcome header
    st.markdown(
        """
        <div style="margin: 6px 0 18px 0;"></div>
        <h2 style="margin-bottom:0.25rem">Welcome</h2>
        <p style="color:#334155; font-size:1.05rem; margin-top:0;">
           Use the quick actions below to jump right into the app.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # Quick Action “cards”
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            """
            <div class="rs-card">
              <div class="rs-kpi-label">Explore data</div>
              <div class="rs-kpi-value" style="font-size:20px;">Dashboard</div>
              <div style="margin-top:6px; color:#475569;">
                KPIs, job table, and top skills.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Dashboard", key="nav_to_dashboard"):
            st.session_state["page"] = "Dashboard"
            st.rerun()

    with c2:
        st.markdown(
            """
            <div class="rs-card">
              <div class="rs-kpi-label">Browse postings</div>
              <div class="rs-kpi-value" style="font-size:20px;">Jobs</div>
              <div style="margin-top:6px; color:#475569;">
                Filter by role/location and export CSV.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Jobs", key="nav_to_jobs"):
            st.session_state["page"] = "Jobs"
            st.rerun()

    with c3:
        st.markdown(
            """
            <div class="rs-card">
              <div class="rs-kpi-label">Skills focus</div>
              <div class="rs-kpi-value" style="font-size:20px;">Skills</div>
              <div style="margin-top:6px; color:#475569;">
                See top in-demand skills from the filters.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Skills", key="nav_to_skills"):
            st.session_state["page"] = "Skills"
            st.rerun()

    st.markdown("---")

elif page == "Dashboard":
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
    st.download_button("Export CSV",
                       data=filtered.to_csv(index=False).encode("utf-8"),
                       file_name="jobs.csv", mime="text/csv")
    render_table(filtered)

elif page == "Skills":
    render_kpis(filtered)
    st.markdown("---")
    render_skills_chart(filtered, topn_val=topn)

elif page == "Insights":
    st.subheader("Insights (Coming Soon)")
    st.info("Auto-generated insights will appear here.")

elif page == "AI":
    st.subheader("AI Assistant (Coming Soon)")
    st.info("Chat with your data here.")

elif page == "Expo":
    st.subheader("Export Center")
    st.download_button("Export CSV", data=filtered.to_csv(
        index=False).encode("utf-8"), file_name="jobs.csv", mime="text/csv")
    st.download_button("Export JSON", data=filtered.to_json(
        orient="records", indent=2), file_name="jobs.json", mime="application/json")

else:  # About
    st.subheader("About this project")
    st.markdown("""
    ### Rowdy SkillSync – Empowering Students, Guiding Faculty, Connecting Employers

    **Goal**  
    Analyze job postings to surface in-demand skills and salary ranges.

    **Stack**  
    Streamlit, Pandas, Plotly (SQLite later).

    **Team**  
    UI, Data/ETL, Analytics, AI/Reports.

    **Next Steps**  
    - Replace sample data with live database integration.  
    - Expand visualization options (salary distribution, trends over time).  
    - Add AI-powered career advisor for personalized recommendations.  
    - Scale to handle larger datasets and concurrent users.  
    """)
