import streamlit as st
from utils.ui_helpers import apply_custom_theme
import pandas as pd
from services.task_service import TaskService
import plotly.express as px

st.set_page_config(page_title="Analytics", layout="wide")
apply_custom_theme()

if 'user' not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

st.title("📈 Analytics & Reports")

tasks = TaskService.get_tasks_by_user(st.session_state.user['user_id'])
if not tasks:
    st.info("Not enough data. Complete some tasks first.")
    st.stop()

df = pd.DataFrame([t.to_dict() for t in tasks])

st.subheader("Task Completion Yield")
completed = len(df[df['status'] == 'Completed'])
total = len(df)
yield_pct = (completed / total) * 100 if total > 0 else 0
st.progress(yield_pct / 100)
st.write(f"Yield: **{yield_pct:.2f}%**")

fig = px.histogram(df, x="category", color="status", barmode="group", title="Tasks by Category")
st.plotly_chart(fig, use_container_width=True)
