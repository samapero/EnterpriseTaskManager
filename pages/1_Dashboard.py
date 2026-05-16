import streamlit as st
from utils.ui_helpers import apply_custom_theme
from services.task_service import TaskService
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard", layout="wide")
apply_custom_theme()

if 'user' not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

st.title("📊 Dashboard")

tasks = TaskService.get_tasks_by_user(st.session_state.user['user_id'])
if not tasks:
    st.info("No tasks available. Go to Task Management to create some!")
    st.stop()

df = pd.DataFrame([t.to_dict() for t in tasks])

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Tasks", len(df))
col2.metric("Completed", len(df[df['status'] == 'Completed']))
col3.metric("In Progress", len(df[df['status'] == 'In Progress']))
col4.metric("Pending", len(df[df['status'] == 'Pending']))

st.markdown("---")
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    fig_status = px.pie(df, names='status', title='Task Status Distribution', color_discrete_sequence=['#F59E0B', '#3B82F6', '#22C55E'])
    st.plotly_chart(fig_status, use_container_width=True)

with col_chart2:
    fig_priority = px.bar(df, x='priority', title='Tasks by Priority', color='priority', color_discrete_map={'High': '#EF4444', 'Medium': '#F59E0B', 'Low': '#22C55E'})
    st.plotly_chart(fig_priority, use_container_width=True)
