"""
Banking Transaction & Fraud Analytics System - Main Application Entrypoint
Serves index.html as the sole and primary UI/UX for SentinelBank AI.
"""

import os
import streamlit as st
import streamlit.components.v1 as components

# Set page configuration with full screen zero-chrome layout
st.set_page_config(
    page_title="SentinelBank AI — Transaction & Fraud Intelligence Platform",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Remove default Streamlit chrome, paddings, header, footer and sidebar
st.markdown("""
<style>
    #MainMenu {visibility: hidden; display: none !important;}
    header {visibility: hidden; display: none !important;}
    footer {visibility: hidden; display: none !important;}
    [data-testid="stSidebar"] {display: none !important;}
    [data-testid="collapsedControl"] {display: none !important;}
    
    .stApp {
        margin: 0 !important;
        padding: 0 !important;
        background-color: #05060f !important;
    }
    
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
        width: 100% !important;
    }
    
    iframe {
        width: 100% !important;
        height: 100vh !important;
        border: none !important;
        display: block !important;
    }
</style>
""", unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

if os.path.exists(INDEX_PATH):
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html_content = f.read()
    components.html(html_content, height=2200, scrolling=True)
else:
    st.error("index.html not found in workspace root.")
