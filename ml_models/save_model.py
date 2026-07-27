"""
PeoplePulse AI — Save Model Artifacts
========================================
Retrains the production model pipeline (preprocessing + Logistic Regression,
matching the model selected as "production candidate" in
train_attrition_model.py) and persists it to disk via joblib, so future
scoring runs don't need to retrain from scratch.

Usage:
    python ml_models/save_model.py
"""

import sys
import pathlib
import joblib
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

PROJECT_ROOT = pathlib.Path(__file__).parent.parent
ARTIFACT_DIR = PROJECT_ROOT / "ml_models" / "artifacts"
ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

# Phase 2 (EMS): engineer_features now lives in the single shared module
# ml_models/features.py. Imported (not redefined) here so this file and
# train_attrition_model.py can no longer drift apart — both consume the
# exact same implementation. Re-exported under this module's namespace so
# `from save_model import engineer_features` (used by score_employees.py)
# continues to resolve unchanged.
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from features import engineer_features


def main():
    print("Loading dataset and engineering features...")
    df = pd.read_csv(PROJECT_ROOT / "data" / "PeoplePulse_HR_Dataset.csv")
    df['Exit_Reason'] = df['Exit_Reason'].fillna('N/A')
    fe = engineer_features(df)

    DROP_COLS = [
        'Employee_ID', 'Employee_Name', 'Manager_ID', 'Job_Level',
        'Performance_Label', 'Exit_Reason', 'Attrition',
        'Level_Median_Salary', 'Level_Avg_Training',
    ]
    FEATURE_COLS = [c for c in fe.columns if c not in DROP_COLS]
    X = fe[FEATURE_COLS].copy()
    y = (fe['Attrition'] == 'Yes').astype(int)

    CATEGORICAL_COLS = X.select_dtypes(include=['object']).columns.tolist()
    NUMERIC_COLS = X.select_dtypes(include=['number']).columns.tolist()

    preprocessor = ColumnTransformer([
        ('num', Pipeline([
            ('impute', SimpleImputer(strategy='median')),
            ('scale', StandardScaler())
        ]), NUMERIC_COLS),
        ('cat', OneHotEncoder(handle_unknown='ignore', drop='first'), CATEGORICAL_COLS),
    ])

    print("Fitting preprocessor + Logistic Regression (production model)...")
    X_transformed = preprocessor.fit_transform(X)

    model = LogisticRegression(class_weight='balanced', max_iter=1000, C=1.0, random_state=42)
    model.fit(X_transformed, y)

    joblib.dump(model, ARTIFACT_DIR / "attrition_model.joblib")
    joblib.dump(preprocessor, ARTIFACT_DIR / "preprocessor.joblib")
    joblib.dump(FEATURE_COLS, ARTIFACT_DIR / "feature_columns.joblib")

    print(f"✅ Model saved: {ARTIFACT_DIR / 'attrition_model.joblib'}")
    print(f"✅ Preprocessor saved: {ARTIFACT_DIR / 'preprocessor.joblib'}")
    print(f"✅ Feature column list saved: {ARTIFACT_DIR / 'feature_columns.joblib'}")
    print(f"\nTo reload: joblib.load('{ARTIFACT_DIR / 'attrition_model.joblib'}')")


if __name__ == "__main__":
    main()
