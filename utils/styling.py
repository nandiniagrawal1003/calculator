import streamlit as st

def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    h1, h2, h3, .hero-title {
        font-family: 'Playfair Display', serif !important;
        color: #1a3a2a;
    }

    .stApp {
        background-color: #F5F0E8;
    }

    .hero-title {
        font-size: 3rem;
        font-weight: 700;
        color: #1a3a2a;
        margin-bottom: 0.2rem;
    }

    .hero-sub {
        font-size: 1.15rem;
        color: #3a3a30;
        margin-bottom: 1.5rem;
    }

    .stat-card, .step-card {
        background-color: #E8E0D0;
        border-radius: 14px;
        padding: 1.3rem;
        border: 1px solid #d8cfb8;
        transition: transform 0.15s ease;
    }
    .stat-card:hover, .step-card:hover {
        transform: translateY(-4px);
        border-color: #2d7a4f;
    }

    .big-number {
        font-family: 'Inter', sans-serif;
        font-variant-numeric: tabular-nums;
        font-size: 2.2rem;
        font-weight: 700;
        color: #2d7a4f;
    }

    div.stButton > button {
        background-color: #2d7a4f;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.6rem 1.4rem;
        font-weight: 600;
    }
    div.stButton > button:hover {
        background-color: #1a3a2a;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)