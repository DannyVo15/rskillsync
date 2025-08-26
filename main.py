import streamlit as st
from frontend.app import show_homepage

# Simple test - connect frontend to main.py
st.title("🚀 ROWDY_SKILLSYNC")

# Call frontend component
show_homepage()