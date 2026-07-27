"""
PeoplePulse AI — Shared Feature Engineering & Risk Segmentation
==================================================================
Phase 2 (Enterprise Modernization Specification): single source of truth
for engineered features and risk-tier assignment, consumed by
train_attrition_model.py, save_model.py, and score_employees.py.

Before this module existed, `engineer_features` was implemented
independently in train_attrition_model.py (Step 2) and save_model.py,
and `risk_tier` was implemented independently in train_attrition_model.py
(Step 10) and score_employees.py with two different signatures. Both
were confirmed identical in behavior during the Phase 2 audit; this
module is that single implementation, unchanged in logic from either
original — consolidated, not rewritten.
"""

import numpy as np
import pandas as pd


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converts raw HRIS columns into relative, trajectory, and interaction
    signals for attrition modeling.

    FEATURE ENGINEERING PHILOSOPHY
    --------------------------------
    Raw HRIS columns capture STATE ("salary = $120,000") but attrition is
    driven by RELATIVE and TRAJECTORY signals ("salary is 15% below peers
    with the same tenure" or "no promotion despite 2x the typical wait").
    Every engineered feature below converts a raw state into a relative,
    trajectory, or interaction signal — these consistently outperform raw
    features in attrition modeling per HR analytics literature (Saradhi &
    Palshikar 2011; IBM HR Analytics benchmark studies).
    """
    fe = df.copy()

    # --- 2.1 Compensation relative-positioning features ---
    level_medians = fe.groupby('Job_Level')['Salary'].median()
    fe['Level_Median_Salary'] = fe['Job_Level'].map(level_medians)
    fe['Compa_Ratio'] = (fe['Salary'] / fe['Level_Median_Salary']).round(4)
    fe['Pay_Deficit_Flag'] = (fe['Compa_Ratio'] < 0.85).astype(int)
    fe['Pay_Premium_Flag'] = (fe['Compa_Ratio'] > 1.15).astype(int)

    # --- 2.2 Career trajectory features ---
    fe['Expected_Promotions'] = fe['Years_At_Company'] / 2.8
    fe['Promotion_Gap'] = np.clip(fe['Expected_Promotions'] - fe['Promotions'], 0, 15).round(2)
    fe['Promotion_Velocity'] = np.where(
        fe['Promotions'] > 0,
        fe['Years_At_Company'] / fe['Promotions'],
        fe['Years_At_Company']  # never promoted: velocity = full tenure (worst case)
    ).round(2)

    # --- 2.3 Engagement & wellbeing composite features ---
    fe['Eng_Sat_Index'] = (fe['Engagement_Score'] * fe['Satisfaction_Score'] / 100).round(2)
    fe['Disengagement_Score'] = (100 - fe['Engagement_Score']).round(2)
    fe['Wellbeing_Composite'] = (
        fe['Engagement_Score'] * 0.4 +
        fe['Satisfaction_Score'] * 0.35 +
        fe['Attendance_Pct'] * 0.25
    ).round(2)

    # --- 2.4 Risk flag interaction features ---
    fe['Chronic_Absence_Flag'] = (fe['Attendance_Pct'] < 85).astype(int)
    fe['Early_Tenure_Flag'] = (fe['Years_At_Company'] < 2).astype(int)
    fe['Late_Career_Flag'] = (fe['Years_At_Company'] > 8).astype(int)
    fe['HIPO_At_Risk'] = (
        (fe['Performance_Rating'] >= 4) & (fe['Engagement_Score'] < 65)
    ).astype(int)
    fe['PIP_Risk'] = (fe['Performance_Rating'] == 1).astype(int)
    fe['Underpaid_HighPerformer'] = (
        (fe['Performance_Rating'] >= 4) & (fe['Compa_Ratio'] < 0.95)
    ).astype(int)

    # --- 2.5 Training investment relative features ---
    level_avg_training = fe.groupby('Job_Level')['Training_Hours'].mean()
    fe['Level_Avg_Training'] = fe['Job_Level'].map(level_avg_training)
    fe['Training_Ratio'] = (fe['Training_Hours'] / fe['Level_Avg_Training']).round(4)
    fe['Training_Underinvestment_Flag'] = (fe['Training_Ratio'] < 0.6).astype(int)

    # --- 2.6 Ordinal encodings (preserve natural ordering for tree models) ---
    level_order = {'L1': 1, 'L2': 2, 'L3': 3, 'L4': 4, 'L5': 5, 'L6': 6, 'L7': 7, 'L8': 8}
    fe['Job_Level_Num'] = fe['Job_Level'].map(level_order)

    # --- 2.7 Department risk context ---
    high_att_depts = ['Customer Success', 'Sales', 'Operations', 'Marketing']
    fe['High_Att_Dept'] = fe['Department'].isin(high_att_depts).astype(int)

    # --- 2.8 Work arrangement ---
    fe['Is_Remote'] = (fe['Work_Mode'] == 'Remote').astype(int)
    fe['Is_Hybrid'] = (fe['Work_Mode'] == 'Hybrid').astype(int)

    # --- 2.9 Leave normalization ---
    fe['Leave_Normalized'] = (fe['Leave_Count'] / 30).round(4)

    return fe


def risk_tier(p: float, p50: float, p85: float, p975: float) -> str:
    """
    Maps a predicted attrition probability to one of 4 HRBP action tiers,
    using percentile thresholds computed on the active-employee population
    (percentile thresholds are scale-invariant under class-rebalancing
    techniques such as class_weight='balanced', unlike fixed absolute
    probability cutoffs — see train_attrition_model.py Step 10 for the
    full segmentation design rationale).

        Critical : p >= p975  (top 2.5%   — "act this week")
        High     : p >= p85   (85th-97.5th percentile — "act this month")
        Medium   : p >= p50   (50th-85th percentile   — "monitor this quarter")
        Low      : otherwise (bottom 50%  — "standard engagement")
    """
    if p >= p975:
        return "Critical"
    if p >= p85:
        return "High"
    if p >= p50:
        return "Medium"
    return "Low"
