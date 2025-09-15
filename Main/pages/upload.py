import streamlit as st
import pandas as pd
from database.db import get_connection, save_to_db

# Page config
st.set_page_config(page_title="Rowdy SkillSync")

# Get database connection
conn = get_connection()

# Title
st.title("Rowdy SkillSync")

# Upload
uploaded_file = st.file_uploader("Upload CSV", type=['csv'])

if uploaded_file:
    # Read CSV
    df = pd.read_csv(uploaded_file)
    
    # Save to database (filtering happens inside save_to_db)
    rows = save_to_db(df, conn)
    if rows > 0:
        st.success(f"✅ Saved {rows} rows to database")
    else:
        st.error("❌ No matching columns found in CSV")
    
    # Show data
    st.dataframe(df)