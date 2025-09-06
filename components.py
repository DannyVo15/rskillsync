# fronted/components.py
import streamlit as st
from components import inject_css, render_header


# Inject global CSS + set favicon to Rowdy mascot
# (favicon shows in the browser tab)

inject_css()
st.set_page_config(
    page_title="Rowdy Skillsync",
    page_icon="fronted/assets/rowdy.png",
    layout="wide"
)


# page header
render_header()

# Show mascot on the Home page
st.image("fronted/assets/rowdy.png", width=120)

# welcome Section
st.subheader("Welcome")
st.markdown(
    """
    Rowdy Skillsync helps you explore **job posting**, discover **in-demand skills**, 
    and compare **salary range** across locations. Use the sidebar to switch pages.
    """
)

# Quick Navigation Cards
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        '<div class="rs-card"><div class="rs-kpi-label">Start here</div>'
        'div class="rs-kpi-value">Dashboard</div>'
        '<div>KPIs, postings table, and Top Skills in one view.</div><div>',
        unsafe_allow_html=True
    )

    with c2:
        st.maerkdown(
            '<div class="rs-card"><div class="rs-kpi-label">Start here</div>'
            '<div class="rs-kpi-value">Jobs</div>'
            '<div>Filter results and export CSV for analysis.</div></div>',
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            '<div class="rs-card"><div class="rs-kpi-label">Trends</div>'
            '<div class=rs-kpi-value">Skills</div?'
            '<div>See most frequent skills across filtered postings.</div></div>',
            unsafe_allow_html=True
        )

        # Project Links
        st.markdown("---")
        st.subheader("Project Links")
        st.markdwon(
            "- **GitHub:** https://github.com/RowdySkillsync  \n"
            "- **Jira Board:** https://rskillsync.atlassian.net/jira/software/projects/SCRUM/boards/1"
        )

        st.caption("@ 2025 RowdySkillsync - Streamlit + Plotly")
