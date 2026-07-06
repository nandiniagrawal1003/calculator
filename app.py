import time
import streamlit as st
from utils.styling import inject_css
from lib.db import init_db

st.set_page_config(page_title="Personal Inflation Tracker", page_icon="📊", layout="wide")
init_db()
inject_css()

# ---------- HERO ----------
st.markdown('<div class="hero-title">Know your real inflation rate.</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-sub">National CPI is an average. Your kitchen, your rent, and your commute aren\'t. '
    'This tool calculates YOUR personal inflation rate using official India CPI data.</div>',
    unsafe_allow_html=True,
)

col1, col2 = st.columns([1, 3])
with col1:
    if st.button("Calculate My Inflation →"):
        st.switch_page("pages/2_🧮_Calculate_Mine.py")

st.markdown("<br>", unsafe_allow_html=True)

# ---------- ANIMATED-ish COUNTER (demo) ----------
st.markdown("#### Example: what a personal inflation number looks like")
placeholder = st.empty()
demo_target = 7.4
for i in range(0, int(demo_target * 10) + 1, 3):
    placeholder.markdown(f'<div class="big-number">{i/10:.1f}%</div>', unsafe_allow_html=True)
    time.sleep(0.02)
placeholder.markdown(f'<div class="big-number">{demo_target:.1f}%</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------- WHY THIS MATTERS ----------
st.markdown("### Why this matters")
c1, c2, c3 = st.columns(3)
stats = [
    ("Food inflation moves fastest", "Food & Beverages carries the single biggest weight (~36%) in India's CPI basket — small price swings there move your budget more than any other category."),
    ("Fuel is the most volatile", "Fuel & Light prices swing sharply with global crude and policy changes, often outpacing headline CPI in short bursts."),
    ("Rural ≠ Urban", "MOSPI publishes separate Rural and Urban CPI series — Housing isn't even weighted in the rural index. Your location changes your real number."),
]
for col, (title, body) in zip([c1, c2, c3], stats):
    with col:
        st.markdown(f'<div class="stat-card"><b>{title}</b><br><br>{body}</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------- HOW IT WORKS ----------
st.markdown("### How it works")
s1, s2, s3 = st.columns(3)
steps = [
    ("1. Enter your spending", "Tell us your monthly ₹ spend across 8 official CPI categories."),
    ("2. We apply official CPI change", "Each category is weighted against real MOSPI CPI % change over your chosen period."),
    ("3. See your personal rate", "Get your rate vs national headline CPI, plus which categories drive it most."),
]
for col, (title, body) in zip([s1, s2, s3], steps):
    with col:
        st.markdown(f'<div class="step-card"><b>{title}</b><br><br>{body}</div>', unsafe_allow_html=True)

st.markdown("<br><br>")
st.caption("Data: MOSPI · RBI DBIE · data.gov.in — see Sources & Methodology for details on current dataset status.")