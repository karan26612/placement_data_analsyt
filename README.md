# Placement Data Analyst

An interactive dashboard for exploring college placement data.
## Live Demo

[Try the Placement Data Analyst](https://placdata26.streamlit.app/)

Use fictional or anonymized data when testing the app.

## Features

- Upload placement data as a CSV.
- Validate required columns, salaries, placement status, and student IDs.
- Filter student records by branch.
- View student counts and placement rates.
- Compare placement outcomes using an interactive chart.
- View median and highest salaries among placed students.
- Download filtered records as a CSV.

## Built with

- Python 3.12
- Streamlit
- pandas
- Plotly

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
| placement_status | Placed or Not placed |
| salary_lpa | Finite, nonnegative number |

Additional columns, such as company, CGPA, and skills, can also be included.

Example:

```csv
student_id,branch,placement_status,salary_lpa
DEMO001,CSE,Placed,12
DEMO002,IT,Not placed,0
```

Use one row per student. LPA means lakhs of Indian rupees per year.

## Metric definitions

- Placement rate: placed students divided by all students in the selected data.
- Median and highest salaries: calculated among placed students only.
- All metrics, charts, and downloads follow the branch filter.

## Current limitations

- The app analyzes uploaded data; AI questions are planned for a later milestone.
- Multiple offers per student are not supported.
- Validation checks salaries and placement status separately; it does not yet enforce salary consistency with placement status.

Use fictional or anonymized student data for public demonstrations.
