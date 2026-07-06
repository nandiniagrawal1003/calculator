import streamlit as st
import plotly.graph_objects as go
from utils.styling import inject_css
from lib.mospi import get_cpi_data, get_headline_series, CATEGORIES

st.set_page_config(page_title="Trends", page_icon="📈", layout="wide")
inject_css()

st.markdown('<div class="hero-title" style="font-size:2.2rem;">CPI Trends</div>', unsafe_allow_html=True)

df = get_cpi_data()

area = st.radio("View", ["Urban", "Rural"], horizontal=True)

# ---------- Headline line chart ----------
headline = get_headline_series(df, area)

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=headline["date"], y=headline["headline_index"],
    mode="lines", line=dict(color="#2d7a4f", width=3),
    name=f"{area} Headline CPI"
))
fig.update_layout(
    plot_bgcolor="#F5F0E8", paper_bgcolor="#F5F0E8",
    font=dict(family="Inter", color="#1a1a14"),
    title=f"{area} Headline CPI — last {len(headline)} months",
    yaxis_title="Index (base varies)", xaxis_title="",
    height=420,
)
st.plotly_chart(fig, use_container_width=True)

st.caption("⚠️ Currently showing placeholder illustrative data — see Sources & Methodology to connect the live data.gov.in API.")

# ---------- Category comparison bar chart ----------
st.markdown("### Category comparison")
period_map = {"3 months": 3, "6 months": 6, "1 year": 12, "3 years": 36}
period_label = st.selectbox("Period", list(period_map.keys()), index=2)
months_back = period_map[period_label]

from lib.mospi import pct_change
cats = [c for c in CATEGORIES if not (c == "Housing" and area == "Rural")]
changes = [pct_change(df, c, area, months_back) for c in cats]

bar = go.Figure(go.Bar(
    x=cats, y=changes,
    marker_color="#2d7a4f",
    text=[f"{v:.1f}%" for v in changes], textposition="outside",
))
bar.update_layout(
    plot_bgcolor="#F5F0E8", paper_bgcolor="#F5F0E8",
    font=dict(family="Inter", color="#1a1a14"),
    title=f"% change over {period_label} ({area})",
    height=450, yaxis_title="% change",
)
st.plotly_chart(bar, use_container_width=True)