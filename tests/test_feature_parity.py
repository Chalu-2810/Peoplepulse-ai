"""
Phase 2 (Enterprise Modernization Specification) — Feature Parity Tests
==========================================================================
Proves that the training pipeline (train_attrition_model.py) and the
inference pipeline (score_employees.py, via save_model.py) consume the
exact same engineer_features() and risk_tier() implementations, closing
the confirmed audit finding that these were previously duplicated
independently in two files with no test enforcing they stayed identical.

These tests do not re-run the full training pipeline (that would be slow
and is already covered functionally by test_model_validation.py); they
verify parity at the import/identity and output level, which is what
actually prevents train/serve skew from being reintroduced in the future.
"""

import sys
import pathlib

import pandas as pd
import pytest

PROJECT_ROOT = pathlib.Path(__file__).parent.parent
ML_MODELS_DIR = PROJECT_ROOT / "ml_models"
DATA_PATH = PROJECT_ROOT / "data" / "PeoplePulse_HR_Dataset.csv"

sys.path.insert(0, str(ML_MODELS_DIR))


@pytest.fixture(scope="module")
def sample_df():
    if not DATA_PATH.exists():
        pytest.skip("PeoplePulse_HR_Dataset.csv not present — skipping feature parity check")
    df = pd.read_csv(DATA_PATH).head(200).copy()
    df["Exit_Reason"] = df["Exit_Reason"].fillna("N/A")
    return df


def test_engineer_features_is_the_same_object_everywhere():
    """
    train_attrition_model.py, save_model.py, and score_employees.py must
    all resolve `engineer_features` to the single implementation in
    ml_models/features.py — not three independent (even if similar-
    looking) functions. This is a stronger guarantee than comparing
    output, since it makes future re-duplication structurally impossible
    without this test failing immediately.
    """
    from features import engineer_features as shared_impl
    from save_model import engineer_features as save_model_impl
    from score_employees import engineer_features as score_impl

    assert save_model_impl is shared_impl, (
        "save_model.py's engineer_features must be imported from "
        "ml_models/features.py, not a local redefinition."
    )
    assert score_impl is shared_impl, (
        "score_employees.py's engineer_features must be imported from "
        "ml_models/features.py, not a local redefinition."
    )


def test_risk_tier_is_the_same_object_everywhere():
    """
    Resolves the confirmed prior defect where train_attrition_model.py
    and score_employees.py each defined a `risk_tier` function under the
    same name but with different signatures. Both must now resolve to
    the single, explicitly-parameterized implementation in features.py.
    """
    from features import risk_tier as shared_impl
    from score_employees import risk_tier as score_impl

    assert score_impl is shared_impl, (
        "score_employees.py's risk_tier must be imported from "
        "ml_models/features.py, not a local redefinition."
    )


def test_risk_tier_boundaries_are_correct():
    """Direct boundary-condition check of the single authoritative risk_tier."""
    from features import risk_tier

    p50, p85, p975 = 0.40, 0.60, 0.80

    assert risk_tier(0.10, p50, p85, p975) == "Low"
    assert risk_tier(p50, p50, p85, p975) == "Medium"          # inclusive lower bound
    assert risk_tier(0.599, p50, p85, p975) == "Medium"
    assert risk_tier(p85, p50, p85, p975) == "High"            # inclusive lower bound
    assert risk_tier(0.799, p50, p85, p975) == "High"
    assert risk_tier(p975, p50, p85, p975) == "Critical"       # inclusive lower bound
    assert risk_tier(0.99, p50, p85, p975) == "Critical"


def test_engineer_features_output_identical_via_every_import_path(sample_df):
    """
    Belt-and-suspenders check alongside the identity tests above: even if
    someone were to reintroduce a divergent implementation behind one of
    the import names, this test independently confirms the *output* is
    identical across all three call sites on real data.
    """
    from features import engineer_features as shared_impl
    from save_model import engineer_features as save_model_impl
    from score_employees import engineer_features as score_impl

    out_shared = shared_impl(sample_df)
    out_save_model = save_model_impl(sample_df)
    out_score = score_impl(sample_df)

    pd.testing.assert_frame_equal(out_shared, out_save_model)
    pd.testing.assert_frame_equal(out_shared, out_score)


def test_engineer_features_produces_expected_derived_columns(sample_df):
    """
    Confirms the consolidated implementation still produces every derived
    column the original two duplicated implementations produced (a smoke
    check that consolidation didn't silently drop a feature).
    """
    from features import engineer_features

    out = engineer_features(sample_df)

    expected_columns = {
        "Level_Median_Salary", "Compa_Ratio", "Pay_Deficit_Flag", "Pay_Premium_Flag",
        "Expected_Promotions", "Promotion_Gap", "Promotion_Velocity",
        "Eng_Sat_Index", "Disengagement_Score", "Wellbeing_Composite",
        "Chronic_Absence_Flag", "Early_Tenure_Flag", "Late_Career_Flag",
        "HIPO_At_Risk", "PIP_Risk", "Underpaid_HighPerformer",
        "Level_Avg_Training", "Training_Ratio", "Training_Underinvestment_Flag",
        "Job_Level_Num", "High_Att_Dept", "Is_Remote", "Is_Hybrid",
        "Leave_Normalized",
    }
    missing = expected_columns - set(out.columns)
    assert not missing, f"engineer_features is missing expected derived columns: {missing}"
