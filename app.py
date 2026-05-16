import streamlit as st
from utils.ui_helpers import apply_custom_theme
from services.auth_service import AuthService

st.set_page_config(page_title="Enterprise Task Manager", page_icon="✅", layout="wide")
apply_custom_theme()

if 'user' not in st.session_state:
    st.session_state.user = None

def login_register():
    st.markdown("<h1 style='text-align: center; color: #3B82F6;'>Enterprise Task Manager</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        tabs = st.tabs(["Login", "Register"])
        
        with tabs[0]:
            l_user = st.text_input("Username", key="l_user")
            l_pass = st.text_input("Password", type="password", key="l_pass")
            if st.button("Login"):
                user = AuthService.login_user(l_user, l_pass)
                if user:
                    st.session_state.user = user.to_dict()
                    st.rerun()
                else:
                    st.error("Invalid credentials")
                    
        with tabs[1]:
            r_user = st.text_input("New Username", key="r_user")
            r_pass = st.text_input("New Password", type="password", key="r_pass")
            if st.button("Register"):
                user = AuthService.register_user(r_user, r_pass)
                if user:
                    st.success("Registration successful. Please login.")
                else:
                    st.error("Username already exists.")

if st.session_state.user is None:
    login_register()
else:
    st.markdown(f"<h2>Welcome, <span class='primary-text'>{st.session_state.user['username']}</span>!</h2>", unsafe_allow_html=True)
    st.write("Please use the sidebar to navigate to **Dashboard** or **Task Management**.")
    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()
