
import sqlite3
import pandas as pd
import os

# Define database schema columns
DB_COLUMNS = ['job_title', 'company', 'skills', 'location', 'salary_min', 'salary_max', 'experience_years']

def get_connection():
    """Get database connection"""

    # DELETE DATABASE FILE FOR FRESH START (Remove this line for to keep data)
    if os.path.exists('data/jobs.db'):
        os.remove('data/jobs.db')
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)

    conn = sqlite3.connect('data/jobs.db')
    
    # Create table if not exists
    conn.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_title TEXT,
            company TEXT,
            skills TEXT,
            location TEXT,
            salary_min INTEGER,
            salary_max INTEGER,
            experience_years TEXT
        )
    ''')
    
    return conn

def save_to_db(df, conn):
    """Save dataframe to database - only save columns that exist in both"""
    # Get columns that exist in both dataframe and database schema
    columns_to_save = [col for col in DB_COLUMNS if col in df.columns]
    
    # If no matching columns, return 0
    if not columns_to_save:
        return 0
    
    # Create new dataframe with only matching columns
    df_filtered = df[columns_to_save]
    
    # Save to database
    df_filtered.to_sql('jobs', conn, if_exists='append', index=False)
    return len(df_filtered)