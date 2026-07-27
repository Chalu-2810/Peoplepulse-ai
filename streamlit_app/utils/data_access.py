"""
PeoplePulse AI — Data Access
===============================
Cached data loading and row-level security (department-based filtering).

Phase 4 (Enterprise Modernization Specification): extracted from
helpers.py's God Module. Content and caching behavior unchanged from
the original.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).parent.parent / "data"


@st.cache_data(show_spinner=False)
def load_hr_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_DIR / "PeoplePulse_HR_Dataset.csv")
    df["Exit_Reason"] = df["Exit_Reason"].fillna("N/A")

    # Derived columns (mirrors Phase 4 calculated columns)
    level_medians = df.groupby("Job_Level")["Salary"].median()
    df["Level_Median_Salary"] = df["Job_Level"].map(level_medians)
    df["Compa_Ratio"] = (df["Salary"] / df["Level_Median_Salary"]).round(4)

    bins = [0, 1, 2, 3, 5, 8, 12, 100]
    labels = ["<1yr","1-2yr","2-3yr","3-5yr","5-8yr","8-12yr","12yr+"]
    df["Tenure_Band"] = pd.cut(df["Years_At_Company"], bins=bins, labels=labels)

    df["Engagement_Tier"] = pd.cut(
        df["Engagement_Score"], bins=[0,40,60,75,100],
        labels=["High Risk","Medium Risk","Low Risk","Engaged"]
    )

    df["Promotion_Gap"] = (df["Years_At_Company"]/2.8 - df["Promotions"]).round(2)
    df["Total_Comp"] = df["Salary"] + df["Bonus"]
    return df


@st.cache_data(show_spinner=False)
def load_risk_predictions() -> pd.DataFrame:
    path = DATA_DIR / "PeoplePulse_Attrition_Predictions.csv"
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()


def filter_by_role(df: pd.DataFrame, user: dict) -> pd.DataFrame:
    """Applies row-level security based on the user's department assignment."""
    if user["department"] is None:
        return df
    return df[df["Department"] == user["department"]]
