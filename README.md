# Placement Data Analyst

An interactive dashboard for exploring college placement data.

## Live Demo

[Try the Placement Data Analyst](https://placdata26.streamlit.app/)

Use fictional or anonymized data when testing the app.

## Demo Video

[Watch or download the 70-second walkthrough](demo/placement-data-analyst-demo.mp4)

A silent, captioned 1080p video using real app screenshots to demonstrate placement metrics, branch filtering, charts, and AI-assisted SQL analysis with explanations.

## Screenshots

Captured from the deployed app using fictional student data.

### Dashboard overview

![Dashboard with branch and year filters and placement metrics](screenshots/dashboard-overview.jpg)

### Placement chart

![Placement outcomes by branch and salary overview](screenshots/placement-chart.jpg)

### AI question and explanation

![AI-selected SQL results and natural-language explanation](screenshots/ai-analysis.jpg)

## Features

- Upload placement data as a CSV.
- Validate required columns, salaries, placement status, and student IDs.
- Filter student records by branch and graduation year.
- View student counts and placement rates.
- Compare placement outcomes using an interactive chart.
- View median and highest salaries among placed students.
- Download filtered records as a CSV.
- Run four predefined SQL analyses with DuckDB.
- Ask free-text questions that Gemini maps to supported analyses.
- Read AI-generated explanations of computed results.

## Built with

- Python 3.12
- Streamlit
- pandas
- Plotly
- DuckDB
- Google Gemini API

## Run locally

Clone the repository and enter its folder:

```powershell
git clone https://github.com/karan26612/placement_data_analsyt.git
cd placement_data_analsyt
```

Create a virtual environment and install dependencies:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the app:

```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard.py
```

Open the Local URL printed in the terminal.

## CSV format

The dashboard requires these columns:

| Column | Expected value |
|---|---|
| student_id | Unique, nonempty student ID |
| branch | Nonempty branch name |
| graduation_year | Whole year between 2000 and 2100 |
| placement_status | Placed or Not placed |
| salary_lpa | Finite, nonnegative number |

Additional columns, such as company, CGPA, and skills, can also be included.

Example:

```csv
student_id,branch,graduation_year,placement_status,salary_lpa
DEMO001,CSE,2026,Placed,12
DEMO002,IT,2026,Not placed,0
```

Use one row per student. LPA means lakhs of Indian rupees per year.

## Metric definitions

- Placement rate: placed students divided by all students in the selected data.
- Median and highest salaries: calculated among placed students only.
- All metrics, charts, and downloads follow the branch and year filters.

## Current limitations

- Free-text questions support four predefined analyses; additional filters must be selected in the dashboard.
- AI explanations may contain mistakes; verify numbers against the result table.
- Gemini API usage limits may temporarily affect AI features.
- Multiple offers per student are not supported.
- Validation checks salaries and placement status separately; it does not yet enforce salary consistency with placement status.

Use fictional or anonymized student data for public demonstrations.
