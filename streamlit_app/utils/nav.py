"""
Shared sidebar navigation rendered on every authenticated page.

Phase 4 (Enterprise Modernization Specification): PAGE_FILE_MAP
previously lived here while ROLE_PAGE_ACCESS/PAGE_LABELS lived in
helpers.py — three page-registry dicts split across two files. All
three now live together in utils/pages_registry.py; this module
imports them from there (still accessible as `nav.PAGE_FILE_MAP` etc.
for any existing external reference, e.g. tests/test_dashboard_validation.py's
`from utils.nav import PAGE_FILE_MAP`).
"""

import datetime
from pathlib import Path

import pandas as pd
import streamlit as st
from utils.pages_registry import ROLE_PAGE_ACCESS, PAGE_LABELS, PAGE_FILE_MAP

_PROJECT_ROOT = Path(__file__).parent.parent.parent
_MODEL_COMPARISON_PATH = _PROJECT_ROOT / "ml_models" / "model_comparison.csv"
_DATA_PATH = _PROJECT_ROOT / "data" / "PeoplePulse_HR_Dataset.csv"
_PRODUCTION_MODEL_NAME = "Logistic Regression"  # matches ml_models/save_model.py


@st.cache_data(show_spinner=False)
def _footer_metadata() -> dict:
    """
    Phase 6 (EMS): previously a hardcoded string ("Data refreshed Jun 14,
    2026 · Model v1.0 (LogReg, AUC 0.601)") that would silently go stale
    the moment the model was retrained or the data refreshed. Now reads
    the AUC directly from model_comparison.csv (the same artifact
    train_attrition_model.py produces) and the data-refresh date from
    the dataset file's own modification time, so this display can't
    drift from what's actually deployed.

    Falls back to a clearly-labeled "unavailable" state rather than
    raising, consistent with load_risk_predictions()'s existing pattern
    of returning a safe default when an expected artifact is missing.
    """
    auc_display = "unavailable"
    if _MODEL_COMPARISON_PATH.exists():
        comparison = pd.read_csv(_MODEL_COMPARISON_PATH)
        match = comparison[comparison["Model"] == _PRODUCTION_MODEL_NAME]
        if not match.empty:
            auc_display = f"{match.iloc[0]['AUC']:.3f}"

    refreshed_display = "unavailable"
    if _DATA_PATH.exists():
        mtime = datetime.datetime.fromtimestamp(_DATA_PATH.stat().st_mtime)
        refreshed_display = mtime.strftime("%b %d, %Y").replace(" 0", " ")

    return {"auc": auc_display, "data_refreshed": refreshed_display}


def render_sidebar(user: dict, active_page: str = ""):
    with st.sidebar:
        st.markdown(f"""
            <div style="text-align:center; padding: 0.5rem 0 1rem 0;">
                <div style="font-size:1.6rem;">👥</div>
                <div style="font-weight:800; font-size:1.15rem;">PeoplePulse AI</div>
                <div style="font-size:0.7rem; opacity:0.6;">Workforce Intelligence</div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"**{user['name']}**")
        st.caption(f"{user['role']}" + (f" · {user['department']}" if user['department'] else " · All Departments"))

        st.markdown("---")

        accessible = ROLE_PAGE_ACCESS.get(user["role"], [])
        for page_key in accessible:
            file = PAGE_FILE_MAP.get(page_key)
            label = PAGE_LABELS.get(page_key, page_key)
            is_active = (page_key == active_page)
            if file:
                if is_active:
                    st.markdown(f"**→ {label}**")
                else:
                    st.page_link(file, label=label)

        st.markdown("---")

        # Dark mode toggle
        dark = st.toggle("🌙 Dark Mode", value=st.session_state.get("dark_mode", False))
        if dark != st.session_state.get("dark_mode", False):
            st.session_state["dark_mode"] = dark
            st.rerun()

        if st.button("🚪 Sign Out", use_container_width=True):
            st.session_state["user"] = None
            st.switch_page("Home.py")

        meta = _footer_metadata()
        st.markdown(f"""
            <div style="font-size:0.65rem; opacity:0.45; text-align:center; margin-top:1rem;">
                v1.0 · Data refreshed {meta['data_refreshed']}<br>Model v1.0 (LogReg, AUC {meta['auc']})
            </div>
        """, unsafe_allow_html=True)


def apply_dark_mode():
    """Inject CSS overrides if dark mode is enabled (Streamlit theme workaround)."""
    if st.session_state.get("dark_mode", False):
        st.markdown("""
            <style>
                .stApp { background-color: #0e1117; color: #e6e6e6; }
                section[data-testid="stSidebar"] { background-color: #161a23; }
                div[data-testid="metric-container"] { background: #1a1f2b; border-color: #2d3343; }
                .pp-card { background: #1a1f2b; border-color: #2d3343; }
            </style>
        """, unsafe_allow_html=True)
