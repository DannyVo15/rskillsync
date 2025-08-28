# RSkillSync

[Features](#features) | [Installation](#installation) | [Tech stack](#tech-stack) | [Project structure](#project-structure)

AI-powered job market insights dashboard that analyzes real job postings to identify trending skills, technologies, and market demands.

## Features

- **Job Data Analysis**: Process and analyze job posting data from CSV files
- **AI-Powered Insights**: Generate intelligent summaries and recommendations using Gemini AI
- **Interactive Visualizations**: Dynamic charts and analytics powered by Plotly
- **Skills Tracking**: Identify trending skills and technologies in the job market
- **Streamlit Dashboard**: Clean, responsive web interface

## Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python3
- **Database**: SQLite
- **AI**: Google Gemini API
- **Visualization**: Plotly
- **Data Processing**: Pandas

## Installation

1. Clone the repository:
```bash
git clone https://github.com/RowdySkillsync/rskillsync.git
cd rskillsync
```

2. Create an enviornment
```bash
python3 -m venv venv
```
- Activate the enviornment
```bash 
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:(optional for now)
```bash
# Create .env file with your API keys
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

5. Run the application:
```bash
streamlit run main.py
```
6. Open ```http://localhost:8501 ```in your browser to see the WebApp running.

7. To stop Environment 

```bash 
deactivate 
```

## Project Structure

```
rskillsync/
├── main.py                 # Main Streamlit application
├── requirements.txt        # Python dependencies
├── ai/                    # AI integration modules
│   ├── recommendations.py # Job/skill recommendations
│   └── summarizer.py      # Data summarization
├── analytics/             # Data visualization
│   ├── charts.py         # Chart generation
│   └── reports.py        # Report generation
├── data/                 # Data storage
│   └── sample_jobs.csv   # Sample job data
├── data_processing/      # Data handling
│   ├── cleaning.py       # Data cleaning utilities
│   └── upload.py         # File upload processing
├── database/             # Database layer
│   └── db.py            # Database operations
├── frontend/             # UI components
│   ├── app.py           # Main app logic
│   └── components.py    # Reusable UI components
└── tests/               # Test files
```

## Usage

1. Upload job posting data via the web interface
2. View AI-generated insights and summaries
3. Explore interactive charts and analytics
4. Download reports and recommendations

## Development

Run tests:
```bash
pytest tests/
```

## Git Guide Docmentation

https://docs.google.com/document/d/1-HO4zbqzgWJ0pczchi0k7RLw1mhRhjbWuAGhB24wMH0/edit?usp=sharing


## Docmentation file 

https://docs.google.com/document/d/1OGwZ45P91RKgWjPBx2xAJJupMZNUkb-yokrigO8MtTo/edit?tab=t.7mevk9agbwyc