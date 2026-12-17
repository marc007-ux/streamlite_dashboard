import pandas as pd
import streamlit as st


st.set_page_config(page_title="Software Projects", layout="wide")
st.title("Software Project Dashboard")

projects = pd.DataFrame(
    [
        {
            "Project": "Customer Portal",
            "Language": "Python",
            "Status": "In progress",
            "Completion": 65,
        },
        {
            "Project": "Inventory API",
            "Language": "TypeScript",
            "Status": "Complete",
            "Completion": 100,
        },
        {
            "Project": "Analytics Dashboard",
            "Language": "Python",
            "Status": "Planning",
            "Completion": 15,
        },
        {
            "Project": "Mobile Companion",
            "Language": "Kotlin",
            "Status": "In progress",
            "Completion": 48,
        },
        {
            "Project": "Deployment Toolkit",
            "Language": "Go",
            "Status": "Complete",
            "Completion": 100,
        },
    ]
)

selected_status = st.sidebar.selectbox(
    "Filter by status",
    ["All statuses", *projects["Status"].unique()],
)

displayed_projects = (
    projects
    if selected_status == "All statuses"
    else projects[projects["Status"] == selected_status]
)

st.dataframe(displayed_projects, use_container_width=True, hide_index=True)