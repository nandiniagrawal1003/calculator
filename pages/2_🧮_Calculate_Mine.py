import streamlit as st
from utils.styling import inject_css
from lib.mospi import get_cpi_data, pct_change, headline_pct_change, CATEGORIES
from lib.inflation import compute_personal_rate, top_contributors
from lib.db import save_result, fetch_history
import plotly.graph_objects as go

st.set_page_config(page_title="Calculate Mine", page_icon="🧮", layout="wide")
inject_css()

st.markdown('<div class="hero-title" style="font-size:2.2rem;">Calculate My Inflation</div>', unsafe_allow_html=True)

df = get_cpi_data()

col_a, col_b = st.columns(2)
with col_a:
    area = st.radio("Area", ["Urban", "Rural"], horizontal=True)
with col_b:
    period_map = {"3 months": 3, "6 months": 6, "1 year": 12, "3 years": 36}
    period_label = st.selectbox("Period", list(period_map.keys()), index=2)
    months_back = period_map[period_label]

st.markdown("### Monthly spend by category (₹)")
cats = [c for c in CATEGORIES if not (c == "Housing" and area == "Rural")]

spend = {}
cols = st.columns(2)
for i, cat in enumerate(cats):
    with cols[i % 2]:
        spend[cat] = st.slider(cat, min_value=0, max_value=50000, value=3000, step=500, key=f"slider_{cat}")
        st.number_input(f"{cat} (exact ₹)", min_value=0, value=spend[cat], step=100, key=f"num_{cat}")
        spend[cat] = st.session_state[f"num_{cat}"]

# ---------- Compute ----------
changes = {cat: pct_change(df, cat, area, months_back) for cat in cats}
personal_rate, contributions = compute_personal_rate(spend, changes)
national_rate = headline_pct_change(df, area, months_back)

st.markdown("---")
st.markdown("### Your result")

r1, r2 = st.columns(2)
with r1:
    st.markdown(f'<div class="big-number">{personal_rate:.2f}%</div>', unsafe_allow_html=True)
    st.caption("Your personal inflation rate")
with r2:
    st.markdown(f'<div class="big-number" style="color:#7ec99a">{national_rate:.2f}%</div>', unsafe_allow_html=True)
    st.caption(f"National {area} headline CPI")

comp = go.Figure(go.Bar(
    x=["You", f"National ({area})"], y=[personal_rate, national_rate],
    marker_color=["#2d7a4f", "#7ec99a"],
    text=[f"{personal_rate:.2f}%", f"{national_rate:.2f}%"], textposition="outside",
))
comp.update_layout(plot_bgcolor="#F5F0E8", paper_bgcolor="#F5F0E8",
                    font=dict(family="Inter", color="#1a1a14"), height=350)
st.plotly_chart(comp, use_container_width=True)

st.markdown("### Top contributors to your rate")
for cat, contrib in top_contributors(contributions):
    st.write(f"**{cat}** — contributes {contrib:.2f} percentage points (spend: ₹{spend[cat]:,})")

if st.button("💾 Save this result to my history"):
    save_result(area, months_back, personal_rate, national_rate, spend)
    st.success("Saved!")

st.markdown("---")
st.markdown("### Your past results")
history = fetch_history()
if history:
    for h in history:
        st.write(f"{h['timestamp']} — {h['area']}, {h['period_months']}mo — "
                  f"You: {h['personal_rate']:.2f}% vs National: {h['national_rate']:.2f}%")
else:
    st.caption("No saved results yet.")