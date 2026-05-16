import streamlit as st
from utils.ui_helpers import apply_custom_theme
from services.task_service import TaskService
from models.task import Task

st.set_page_config(page_title="Task Management", layout="wide")
apply_custom_theme()

if 'user' not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

st.title("✅ Task Management")

with st.expander("➕ Create New Task"):
    with st.form("new_task_form"):
        title = st.text_input("Task Title")
        desc = st.text_area("Description")
        col1, col2 = st.columns(2)
        priority = col1.selectbox("Priority", ["High", "Medium", "Low"], index=1)
        category = col2.text_input("Category", "General")
        due_date = st.date_input("Due Date")
        
        if st.form_submit_button("Add Task"):
            if title:
                t = Task(
                    user_id=st.session_state.user['user_id'],
                    title=title,
                    description=desc,
                    priority=priority,
                    category=category,
                    due_date=str(due_date)
                )
                TaskService.create_task(t)
                st.success("Task Created!")
                st.rerun()
            else:
                st.error("Title is required.")

st.markdown("---")
st.subheader("Your Tasks")

tasks = TaskService.get_tasks_by_user(st.session_state.user['user_id'])
if tasks:
    for t in tasks:
        with st.container():
            col_t1, col_t2, col_t3 = st.columns([3, 1, 1])
            with col_t1:
                st.markdown(f"**{t.title}** ({t.priority})")
                st.caption(f"{t.description[:50]}... | Due: {t.due_date}")
            with col_t2:
                new_status = st.selectbox("Status", ["Pending", "In Progress", "Completed"], index=["Pending", "In Progress", "Completed"].index(t.status), key=f"stat_{t.task_id}")
                if new_status != t.status:
                    t.status = new_status
                    TaskService.update_task(t)
                    st.rerun()
            with col_t3:
                if st.button("Delete", key=f"del_{t.task_id}", type="primary"):
                    TaskService.delete_task(t.task_id)
                    st.rerun()
            st.markdown('---')
else:
    st.info("No tasks found.")
