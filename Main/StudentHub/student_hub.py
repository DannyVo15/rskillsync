import streamlit as st 
from urllib.parse import quote

AUTH_URL = "http://localhost:8502"
RETURN_URL = "http://localhost:8503"

st.set_page_config(page_title="Student Hub", layout="wide")
st.title("Student Hub") 
st.write("Welcome to the Student Hub prototype.")
st.link_button("Open Rowdy SkillSync", f"{AUTH_URL}?return={RETURN_URL}")

with st.container():
    cols = st.columns([1,1,1,1,1,1,2])
    with cols[-1]:
        st.link_button("Open Rowdy SkillSync", f"{AUTH_URL}?return_url={RETURN_URL}")
                       
col1, col2, col3 = st.columns(3)
col4, col5, col6 = st.columns(3)
col7, col8, _ = st.columns(3)
                       

buttons = [
    ("Student Profile (Self-Service Banner)", "https://ssb.msudenver.edu"),
    ("Email (Office 365)", "https://outlook.office.com"),
    ("Degree Progress Report", "https://msudenver.edu"),
    ("Register for Classes", "https://ssb.msudenver.edu/registration"),
    ("Pay Tuition", "https://msudenver.edu/bursar"),
    ("Canvas", "https://canvas.msudenver.edu"),
    ("Workday", "https://wd5.myworkday.com/msudenver"),
    ("Proxy Management", "https://msudenver.edu"),
   
]
for col, (label, link) in zip([col1,col2,col3,col4,col5,col6,col7,col8,], buttons):
    with col:
        if st.button(label):
            st.markdown(f"[Open {label}]([link])", unsafe_allow_html=True)