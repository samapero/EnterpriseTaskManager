import streamlit as st
from utils.ui_helpers import apply_custom_theme
from services.task_service import TaskService
import pandas as pd

st.set_page_config(page_title="Settings", layout="wide")
apply_custom_theme()

if 'user' not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

st.title("⚙️ Settings")
st.write("Manage your application settings and data here.")

st.subheader("Data Export")
tasks = TaskService.get_tasks_by_user(st.session_state.user['user_id'])
if tasks:
    df = pd.DataFrame([t.to_dict() for t in tasks])
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download Tasks as CSV", data=csv, file_name="tasks_export.csv", mime="text/csv")
else:
    st.info("No tasks to export.")
