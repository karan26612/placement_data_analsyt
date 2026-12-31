import streamlit as st
import pandas as pd
import plotly.express as px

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
    # Read the CSV once. Preserve leading zeros in student IDs.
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

    # Check required columns before accessing them.
    required_columns = [
        "student_id",
        "branch",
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

    # Calculate placement metrics.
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

    # Display salary metrics.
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
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download filtered CSV",
        data=csv_data,
        file_name="filtered_placements.csv",
        mime="text/csv"
    )

else:
    st.info("Upload a CSV file to get started.")