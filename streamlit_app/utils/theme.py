"""
PeoplePulse AI — Theme & Presentation
========================================
Brand colors, custom CSS, and the shared page header component.

Phase 4 (Enterprise Modernization Specification): extracted from
helpers.py's God Module. Content unchanged from the original.
"""

import streamlit as st

BRAND_COLORS = {
    "primary": "#0066CC",
    "primary_light": "#E6F1FB",
    "secondary": "#1D9E75",
    "secondary_light": "#E1F5EE",
    "warning": "#BA7517",
    "warning_light": "#FAEEDA",
    "danger": "#D85A30",
    "danger_light": "#FAECE7",
    "purple": "#534AB7",
    "purple_light": "#EEEDFE",
}

CUSTOM_CSS = """
<style>
    .main { padding-top: 1rem; }
    div[data-testid="metric-container"] {
        background: var(--background-color);
        border: 1px solid rgba(128,128,128,0.2);
        border-radius: 10px;
        padding: 12px 16px;
    }
    .pp-header {
        display: flex; align-items: center; justify-content: space-between;
        padding-bottom: 0.5rem; margin-bottom: 1rem;
        border-bottom: 1px solid rgba(128,128,128,0.2);
    }
    .pp-title { font-size: 1.6rem; font-weight: 700; }
    .pp-subtitle { font-size: 0.85rem; opacity: 0.65; }
    .pp-badge {
        display: inline-block; padding: 2px 10px; border-radius: 12px;
        font-size: 0.72rem; font-weight: 600; margin-right: 4px;
    }
    .pp-badge-blue { background: #E6F1FB; color: #185FA5; }
    .pp-badge-green { background: #E1F5EE; color: #0F6E56; }
    .pp-badge-amber { background: #FAEEDA; color: #854F0B; }
    .pp-badge-red { background: #FAECE7; color: #993C1D; }
    .pp-card {
        border: 1px solid rgba(128,128,128,0.2); border-radius: 12px;
        padding: 1rem; margin-bottom: 0.75rem;
    }
    section[data-testid="stSidebar"] { width: 290px !important; }
</style>
"""


def render_header(title: str, subtitle: str, user: dict):
    role_badge_class = {
        "CEO/CHRO": "pp-badge-blue", "HR Director": "pp-badge-blue",
        "HRBP": "pp-badge-green", "Total Rewards": "pp-badge-amber",
        "Admin": "pp-badge-red"
    }.get(user["role"], "pp-badge-blue")

    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    st.markdown(f"""
        <div class="pp-header">
            <div>
                <div class="pp-title">{title}</div>
                <div class="pp-subtitle">{subtitle}</div>
            </div>
            <div style="text-align:right">
                <div style="font-weight:600">{user['name']}</div>
                <span class="pp-badge {role_badge_class}">{user['role']}</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
