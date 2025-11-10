# Main/WelcomePage.py
import streamlit as st
st.set_page_config(page_title="Rowdy SkillSync", layout="wide")

qs = st.query_params
user = qs.get("u", [st.session_state.get("user", "Guest")])[0]

st.title(f"Welcome to Rowdy SkillSync, {user}")
st.write("You've successfully logged in through the fully connection flow!")
st.markdown("---")

st.subheader("Dashboard Overview")
st.write("""
This is where your personalized dashboard will appear - 
showing your analytics, saved data, or recommendations.
""")

col1, col2 = st.columns(2)
with col1:
    st.metric("Profile Completeness", "85 %")
with col2:
    st.metric("Skill Matches", "12 New Opportunities")

if st.button("Log out"):
    st.session_state.clear()
    st.switch_page("http://localhost:8501")
