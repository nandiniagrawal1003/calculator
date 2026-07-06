import streamlit as st
from utils.styling import inject_css

st.set_page_config(page_title="Sources & Methodology", page_icon="📚", layout="wide")
inject_css()

st.markdown('<div class="hero-title" style="font-size:2.2rem;">Sources & Methodology</div>', unsafe_allow_html=True)

st.warning(
    "**Current data status:** this app is running on placeholder CPI data generated in "
    "`lib/mospi.py` (realistic category weights & trend rates, but not live government figures). "
    "See the 'Going live' section below to connect the real data.gov.in API."
)

st.markdown("""
### Data sources
- **MOSPI** (mospi.gov.in) — official source for India's CPI, released monthly.
- **RBI DBIE** (dbie.rbi.org.in) — historical CPI/WPI series, used for long-run cross-referencing.
- **data.gov.in** (api.data.gov.in) — REST API layer on top of MOSPI data, easiest for programmatic access.

### How your personal rate is calculated
""")

st.latex(r"\text{Personal rate} = \sum_{i} \left(\frac{\text{spend}_i}{\text{total spend}}\right) \times \text{CPI \% change}_i")

st.markdown("""
For each category you enter spend for, we calculate its share of your total monthly spend,
then multiply that share by the official CPI % change for that category over your chosen period,
and sum across all categories.

CPI % change itself is: `(current index − base index) / base index × 100`

Base year for India's current CPI series is **2012 = 100**.

### Going live with real data
1. Register a free API key at [data.gov.in](https://data.gov.in).
2. In `lib/mospi.py`, replace the body of `get_cpi_data()` with a `requests.get()` call to
   `https://api.data.gov.in/resource/<resource-id>?api-key=<your-key>&format=json`.
3. Reshape the response into the same long-format DataFrame (`date`, `area`, `category`, `index_value`) —
   everything else in the app will keep working unchanged.
""")

with st.expander("FAQ: Why isn't my rate the same as the news headline?"):
    st.write("Headline CPI is a national average weighted across all Indian households. Your personal spending mix will almost never match that average exactly — that's the whole point of this tool.")

with st.expander("FAQ: Why is Housing excluded for Rural?"):
    st.write("MOSPI's official Rural CPI series gives Housing a weight of zero, so it's excluded from rural calculations to match the real methodology.")