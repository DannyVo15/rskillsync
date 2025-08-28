import pandas as pd

import plotly.express as px

# Load the dataset
filepath = "C:/Users/elves/Downloads/rskillsync/data/Jobdataset.csv"
df = pd.read_csv(filepath)

# Preview columns to adjust plotting as needed
print(df.columns)

# Example: Plot most popular job types
if 'Job_Title' in df.columns:
    job_type_counts = df['Job_Title'].value_counts().reset_index()
    job_type_counts.columns = ['Job_Title', 'Count']
    fig1 = px.bar(job_type_counts, x='Job_Title', y='Count', title='Most Popular Job Types')
    fig1.show()

# Example: Plot pay scales (assuming 'Salary' column exists)
if 'Salary_Estimate' in df.columns:
    fig2 = px.histogram(df, x='Salary_Estimate', nbins=30, title='Salary Distribution')
    fig2.show()

# Example: Plot requirements (assuming 'Requirements' column exists and is categorical)
if 'Degree' in df.columns:
    # If requirements are comma-separated, explode them
    reqs = df['Requirements'].dropna().str.split(',').explode().str.strip()
    req_counts = reqs.value_counts().reset_index()
    req_counts.columns = ['Requirement', 'Count']
    fig3 = px.bar(req_counts.head(20), x='Requirement', y='Count', title='Top 20 Job Requirements')
    fig3.show()