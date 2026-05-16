import streamlit as st

def apply_custom_theme():
    # Inject custom CSS for Glassmorphism and theme colors
    css = """
    <style>
    .stApp {
        background-color: #0F172A;
        color: white;
    }
    .stCard {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        padding: 20px;
        margin-bottom: 20px;
    }
    .primary-text { color: #3B82F6; }
    .success-text { color: #22C55E; }
    .warning-text { color: #F59E0B; }
    .error-text { color: #EF4444; }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
