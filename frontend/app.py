import streamlit as st

def show_homepage():
    """Simple hello world from frontend"""
    st.write("## Hello World from Frontend! 👋")
    st.write("Frontend connection is working!")
    
    # Simple test input
    name = st.text_input("What's your name?")
    if name:
        st.write(f"Hello {name}! Welcome to ROWDY_SKILLSYNC 🚀")