import pandas as pd

import plotly.express as px



def job_title_display():
    # Load the dataset
    filepath = "../rskillsync/data/Jobdataset.csv"
    df = pd.read_csv(filepath)

    # Preview columns to adjust plotting as needed
    print(df.columns)
    # Example: Plot most popular job types
    if 'Job_Title' in df.columns:
        job_type_counts = df['Job_Title'].value_counts().reset_index()
        job_type_counts.columns = ['Job_Title', 'Count']
        fig1 = px.bar(job_type_counts, x='Job_Title', y='Count', title='Most Popular Job Types')
        fig1.show()


def salaryEstimateDisplay():
    # Load the dataset
    filepath = "../rskillsync/data/Jobdataset.csv"
    df = pd.read_csv(filepath)

    # Preview columns to adjust plotting as needed
    print(df.columns)
    # Example: Plot pay scales (assuming 'Salary' column exists)
    if 'Salary_Estimate' in df.columns and 'Avg_SalaryK' in df.columns:
        # Sort salary estimates from low to high
        sorted_df = df.sort_values(by='Avg_SalaryK', ascending=True)
        fig2 = px.histogram(
            sorted_df,
            x='Avg_SalaryK',
            nbins=40,
            title='Salary Distribution (Sorted)',
            labels={'Avg_SalaryK': 'Average Salary (K USD)'}
        )
        fig2.update_layout(
            xaxis_title='Average Salary (K USD)',
            yaxis_title='Number of Jobs',
            xaxis=dict(
                tickmode='linear',
                tick0=0,
                dtick=10  # Show labels every 10K
            ),
            yaxis=dict(
                tickmode='linear',
                tick0=0,
                dtick=10  # Show labels every 5 jobs
            ),
        
            bargroupgap=0.01  # Extra gap between groups if any
        )
        # Add pillar (bin) labels
        fig2.update_traces(
            texttemplate='%{x}', 
            textposition='inside',
            marker_line_width=2,  # Add separator lines between bars
            marker_line_color='black'
        )
        fig2.show()


def requirementDisplay():
    # Load the dataset
    filepath = "../rskillsync/data/Jobdataset.csv"
    df = pd.read_csv(filepath)

    # Preview columns to adjust plotting as needed
    print(df.columns)
    # Example: Plot requirements (based on individual requirement columns)
    requirement_columns = ['Python', 'spark', 'aws', 'excel', 'sql_', 'sas', 'keras', 'pytorch', 'scikit', 'tensor', 'hadoop', 'tableau', 'bi', 'flink', 'mongo']
    existing_columns = [col for col in requirement_columns if col in df.columns]

    if existing_columns:
        # Count how many jobs require each skill (assuming 1/True/yes means required)
        req_counts = {}
        for col in existing_columns:
            req_counts[col] = df[col].notnull().sum() if df[col].dtype == object else df[col].astype(bool).sum()
        req_counts_df = pd.DataFrame(list(req_counts.items()), columns=['Requirement', 'Count'])
        fig3 = px.bar(req_counts_df.sort_values('Count', ascending=False), x='Requirement', y='Count', title='Job Requirements Frequency')
        fig3.show()
