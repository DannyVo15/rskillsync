import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Rowdy Skillsync", layout="wide")

# sample data
data = [
    {"title": "Data Analyst", "company": "HealthCore", "location": "Denver, CO",
     "salary_min": 65000, "salary_max": 85000, "skills": "SQL, Python, Tableau"},
    {"title": "Data Scientist", "company": "EcoSense", "location": "Portland, OR",
     "salary_min": 95000, "salary_max": 130000, "skills": "Python, TensorFlow, SQL"},
    {"title": "BI Developer", "company": "FinPeak", "location": "Austin, TX",
     "salary_min": 80000, "salary_max": 110000, "skills": "SQL, Power BI, ETL"},
]
df = pd.DataFrame(data)

# ---- sidebar filters ----
st.sidebar.header("Filters")
location = st.sidebar.selectbox(
    "Location", ["All"] + sorted(df["location"].unique().tolist())
)
role = st.sidebar.text_input("Role contains", "")

# ---- apply filters ----
filtered = df.copy()
if location != "All":
    filtered = filtered[filtered["location"] == location]
if role:
    filtered = filtered[filtered["title"].str.contains(role, case=False)]

# ---- KPIs ----
st.title("Rowdy Skillsync - Job Skills Insights (Demo)")
col1, col2, col3 = st.columns(3)
col1.metric("Postings", len(filtered))
col2.metric("Locations", filtered["location"].nunique())
if not filtered.empty:
    avg_min = int(filtered["salary_min"].mean())
    avg_max = int(filtered["salary_max"].mean())
    col3.metric("Avg Salary Range", f"${avg_min:,} - ${avg_max:,}")
else:
    col3.metric("Avg Salary Range", "N/A")

# ---- table ----
st.subheader("Filtered Job Postings")
st.dataframe(filtered, use_container_width=True)

# ---- top skills chart ----
st.subheader("Top Skills (from sample data)")
skills = []
for s in filtered["skills"]:
    skills.extend([x.strip() for x in s.split(",") if x.strip()])
skills_df = pd.DataFrame(skills, columns=["skill"])
if not skills_df.empty:
    skill_counts = skills_df["skill"].value_counts().reset_index()
    skill_counts.columns = ["skill", "count"]
    fig = px.bar(skill_counts, x="count", y="skill",
                 orientation="h", title="Top Skills")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No skills to show for the current filters.")
