import streamlit as st
import pandas as pd
import plotly.express as px
import duckdb

st.set_page_config(
    page_title="Placement Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Placement Data Analyst")
st.write("Upload placement data and explore student outcomes.")

uploaded_file = st.file_uploader(
    "Upload your placement CSV",
    type=["csv"]
)

if uploaded_file is not None:
    # Read the CSV and preserve leading zeros in student IDs.
    try:
        df = pd.read_csv(
            uploaded_file,
            dtype={"student_id": "string"}
        )
    except (
        pd.errors.EmptyDataError,
        pd.errors.ParserError,
        UnicodeDecodeError
    ):
        st.error("Please upload a readable CSV with a header row.")
        st.stop()

    # Validate required columns.
    required_columns = [
        "student_id",
        "branch",
        "graduation_year",
        "placement_status",
        "salary_lpa"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )
        st.stop()

    if df.empty:
        st.error("The CSV contains no student records.")
        st.stop()

    # Validate salaries.
    df["salary_lpa"] = pd.to_numeric(
        df["salary_lpa"],
        errors="coerce"
    )

    valid_salaries = (
        df["salary_lpa"].notna()
        & df["salary_lpa"].ge(0)
        & df["salary_lpa"].lt(float("inf"))
    )

    if not valid_salaries.all():
        st.error(
            "Salary values must be valid, nonnegative numbers."
        )
        st.stop()

    # Normalize and validate placement status.
    df["placement_status"] = (
        df["placement_status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    invalid_status = ~df["placement_status"].isin(
        ["placed", "not placed"]
    )

    if invalid_status.any():
        st.error(
            "Placement status must be 'Placed' or 'Not placed'."
        )
        st.dataframe(df.loc[invalid_status], hide_index=True)
        st.stop()

    df["placement_status"] = df["placement_status"].map({
        "placed": "Placed",
        "not placed": "Not placed"
    })

    # Validate student IDs.
    df["student_id"] = df["student_id"].str.strip()

    missing_id = (
        df["student_id"].isna()
        | df["student_id"].eq("")
    )

    if missing_id.any():
        st.error("Every student must have a student ID.")
        st.stop()

    duplicate_id = df["student_id"].duplicated(keep=False)

    if duplicate_id.any():
        st.error(
            "Duplicate student IDs found. Use one row per student."
        )
        st.dataframe(df.loc[duplicate_id], hide_index=True)
        st.stop()

    # Validate branch names.
    df["branch"] = (
        df["branch"]
        .astype("string")
        .str.strip()
    )

    missing_branch = (
        df["branch"].isna()
        | df["branch"].eq("")
    )

    if missing_branch.any():
        st.error("Every student must have a branch.")
        st.stop()

    # Validate graduation years.
    df["graduation_year"] = pd.to_numeric(
        df["graduation_year"],
        errors="coerce"
    )

    valid_years = (
        df["graduation_year"].between(2000, 2100)
        & df["graduation_year"].mod(1).eq(0)
    )

    if not valid_years.all():
        st.error(
            "Graduation year must be a whole number "
            "between 2000 and 2100."
        )
        st.stop()

    df["graduation_year"] = df["graduation_year"].astype(int)

    st.success("File uploaded and validated successfully!")

    # Choose and apply a branch filter.
    branch_options = ["All branches"] + sorted(
        df["branch"].unique().tolist()
    )

    selected_branch = st.selectbox(
        "Select a branch",
        options=branch_options
    )

    if selected_branch != "All branches":
        df = df[df["branch"] == selected_branch].copy()

    # Choose a graduation year from the selected branch's data.
    year_options = ["All years"] + sorted(
        df["graduation_year"].unique().tolist()
    )

    selected_year = st.selectbox(
        "Select graduation year",
        options=year_options
    )

    if selected_year != "All years":
        df = df[
            df["graduation_year"] == selected_year
        ].copy()

    if df.empty:
        st.info("No students match the selected filters.")
        st.stop()

    # Calculate placement metrics after applying both filters.
    total_students = len(df)

    placed_df = df[
        df["placement_status"] == "Placed"
    ]

    placed_students = len(placed_df)

    placement_rate = (
        placed_students / total_students * 100
        if total_students > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", total_students)
    col2.metric("Placed Students", placed_students)
    col3.metric("Placement Rate", f"{placement_rate:.1f}%")

    # Display salary metrics for placed students only.
    st.subheader("Salary Overview")

    if not placed_df.empty:
        salary_col1, salary_col2 = st.columns(2)

        salary_col1.metric(
            "Median Salary",
            f"{placed_df['salary_lpa'].median():.2f} LPA"
        )

        salary_col2.metric(
            "Highest Salary",
            f"{placed_df['salary_lpa'].max():.2f} LPA"
        )
    else:
        st.info("No placed students in this selection.")

    # Build the placement chart.
    st.subheader("Placement Outcomes by Branch")

    branch_counts = (
        df.groupby(["branch", "placement_status"])
        .size()
        .reset_index(name="students")
    )

    fig = px.bar(
        branch_counts,
        x="branch",
        y="students",
        color="placement_status",
        barmode="group",
        labels={
            "branch": "Branch",
            "students": "Number of Students",
            "placement_status": "Placement Status"
        },
        color_discrete_map={
            "Placed": "#0d9488",
            "Not placed": "#94a3b8"
        }
    )

    fig.update_yaxes(dtick=1)
    st.plotly_chart(fig)

    # Display filtered student records.
    st.subheader("Placement Data")
    st.dataframe(df, hide_index=True)

    # Download the rows remaining after both filters.
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download filtered CSV",
        data=csv_data,
        file_name="filtered_placements.csv",
        mime="text/csv"
    )
    st.subheader("Choose an Analysis")
    st.caption(
        "Results follow your branch and graduation-year filters. "
        "Salary results include placed students only."
    )

    analysis_queries = {
        "What is the placement rate by branch?": """
            SELECT
                branch,
                COUNT(*) AS total_students,
                SUM(
                    CASE WHEN placement_status = 'Placed'
                    THEN 1 ELSE 0 END
                ) AS placed_students,
                ROUND(
                    100.0 * SUM(
                        CASE WHEN placement_status = 'Placed'
                        THEN 1 ELSE 0 END
                    ) / COUNT(*),
                    1
                ) AS placement_rate_percent
            FROM placements
            GROUP BY branch
            ORDER BY placement_rate_percent DESC, branch
        """,

        "What are the median and highest salaries by branch?": """
            SELECT
                branch,
                COUNT(*) AS placed_students,
                ROUND(
                    MEDIAN(salary_lpa), 2
                ) AS median_salary_lpa,
                MAX(salary_lpa) AS highest_salary_lpa
            FROM placements
            WHERE placement_status = 'Placed'
            GROUP BY branch
            ORDER BY median_salary_lpa DESC, branch
        """,

        "How do placement rates compare across graduation years?": """
            SELECT
                graduation_year,
                COUNT(*) AS total_students,
                SUM(
                    CASE WHEN placement_status = 'Placed'
                    THEN 1 ELSE 0 END
                ) AS placed_students,
                ROUND(
                    100.0 * SUM(
                        CASE WHEN placement_status = 'Placed'
                        THEN 1 ELSE 0 END
                    ) / COUNT(*),
                    1
                ) AS placement_rate_percent
            FROM placements
            GROUP BY graduation_year
            ORDER BY graduation_year
        """,

        "Which five placed students have the highest salaries?": """
            SELECT
                student_id,
                branch,
                graduation_year,
                salary_lpa
            FROM placements
            WHERE placement_status = 'Placed'
            ORDER BY salary_lpa DESC, student_id
            LIMIT 5
        """
    }

    selected_question = st.selectbox(
        "Select a question",
        options=list(analysis_queries.keys())
    )

    query = analysis_queries[selected_question]

    connection = duckdb.connect(database=":memory:")

    try:
        connection.register("placements", df)
        sql_result = connection.execute(query).df()
    finally:
        connection.close()

    if sql_result.empty:
        st.info("No matching records for this analysis.")
    else:
        st.dataframe(sql_result, hide_index=True)

    with st.expander("View SQL query"):
        st.code(query, language="sql")
else:
    st.info("Upload a CSV file to get started.")