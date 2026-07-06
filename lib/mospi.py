"""
Data layer for India CPI figures.

CURRENT STATE: generates a realistic, labeled PLACEHOLDER dataset
(category weights and trend rates loosely modeled on published MOSPI
CPI combined weights). This is NOT live government data.

TO GO LIVE:
1. Register a free API key at https://data.gov.in
2. Replace `get_cpi_data()` below with a requests.get() call to
   https://api.data.gov.in/resource/<resource-id>?api-key=<key>&format=json
3. Parse the JSON into the same long-format DataFrame shape
   (columns: date, area, category, index_value) so nothing else
   in the app needs to change.
"""

import numpy as np
import pandas as pd
import streamlit as st

CATEGORIES = {
    "Food & Beverages":            {"weight": 0.361, "trend": 0.070, "vol": 0.015},
    "Housing":                     {"weight": 0.108, "trend": 0.045, "vol": 0.006},
    "Fuel & Light":                {"weight": 0.079, "trend": 0.090, "vol": 0.030},
    "Clothing & Footwear":         {"weight": 0.065, "trend": 0.040, "vol": 0.005},
    "Transport & Communication":   {"weight": 0.084, "trend": 0.050, "vol": 0.012},
    "Healthcare":                  {"weight": 0.059, "trend": 0.060, "vol": 0.008},
    "Education":                   {"weight": 0.042, "trend": 0.055, "vol": 0.004},
    "Miscellaneous":               {"weight": 0.202, "trend": 0.050, "vol": 0.010},
}

N_MONTHS = 36  # 3 years of monthly history
BASE_INDEX = 100.0


@st.cache_data
def get_cpi_data() -> pd.DataFrame:
    """Returns long-format DataFrame: date, area, category, index_value"""
    rng = np.random.default_rng(42)
    dates = pd.date_range(end=pd.Timestamp.today().normalize(), periods=N_MONTHS, freq="MS")

    rows = []
    for area, area_mult in [("Urban", 1.0), ("Rural", 0.92)]:
        for cat, params in CATEGORIES.items():
            if cat == "Housing" and area == "Rural":
                continue  # MOSPI gives Housing zero weight in rural index
            index = BASE_INDEX
            monthly_trend = (params["trend"] * area_mult) / 12
            for d in dates:
                noise = rng.normal(0, params["vol"])
                index = index * (1 + monthly_trend + noise)
                rows.append({"date": d, "area": area, "category": cat, "index_value": round(index, 2)})

    return pd.DataFrame(rows)


def get_headline_series(df: pd.DataFrame, area: str) -> pd.DataFrame:
    """Weighted-average headline CPI index for an area, by date."""
    sub = df[df["area"] == area].copy()
    weights = {c: p["weight"] for c, p in CATEGORIES.items()}
    sub["weight"] = sub["category"].map(weights)
    sub["weighted"] = sub["index_value"] * sub["weight"]
    grouped = sub.groupby("date").agg(total_weighted=("weighted", "sum"), total_weight=("weight", "sum"))
    grouped["headline_index"] = grouped["total_weighted"] / grouped["total_weight"]
    return grouped.reset_index()[["date", "headline_index"]]


def pct_change(df: pd.DataFrame, category: str, area: str, months_back: int) -> float:
    sub = df[(df["category"] == category) & (df["area"] == area)].sort_values("date")
    if len(sub) < months_back + 1:
        months_back = len(sub) - 1
    if months_back <= 0:
        return 0.0
    current = sub.iloc[-1]["index_value"]
    past = sub.iloc[-1 - months_back]["index_value"]
    return round((current - past) / past * 100, 2)


def headline_pct_change(df: pd.DataFrame, area: str, months_back: int) -> float:
    headline = get_headline_series(df, area).sort_values("date")
    if len(headline) < months_back + 1:
        months_back = len(headline) - 1
    if months_back <= 0:
        return 0.0
    current = headline.iloc[-1]["headline_index"]
    past = headline.iloc[-1 - months_back]["headline_index"]
    return round((current - past) / past * 100, 2)