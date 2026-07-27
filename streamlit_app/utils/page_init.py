"""
PeoplePulse AI — Page Initialization Facade
===============================================
Collapses the 6-line boilerplate sequence previously repeated verbatim
across all 11 page files:

    st.set_page_config(...)
    user = require_login()
    if not has_access(user, "<page_key>"): st.error(...); st.stop()
    render_sidebar(user, active_page="<page_key>")
    apply_dark_mode()
    render_header(...)

into a single call (Phase 5, Enterprise Modernization Specification).

Data loading (load_hr_data, filter_by_role, load_risk_predictions) is
DELIBERATELY NOT included here: pages vary in when and how they filter
(e.g. Predictive Analytics filters a merged risk+HR dataframe, not the
raw HR load, at a later point in the script), so folding data loading
into this helper would either force a behavior change on that page or
require ad hoc special-casing — both riskier than leaving each page's
data-loading line(s) exactly where they already are.
"""

import streamlit as st

from utils.auth import require_login
from utils.rbac import has_access
from utils.nav import render_sidebar, apply_dark_mode
from utils.theme import render_header


def init_page(page_title: str, page_icon: str, page_key: str,
              header_title: str, header_subtitle: str,
              access_denied_message: str = None) -> dict:
    """
    Must be called as the very first statement in a page script — before
    any other Streamlit command — since st.set_page_config() is only
    valid as the first Streamlit call in a script (a Streamlit framework
    requirement, not a choice made by this refactor).

    Returns the authenticated user dict, exactly as require_login() did
    before this consolidation, so call sites are a straight substitution.
    """
    st.set_page_config(page_title=f"{page_title} | PeoplePulse AI", page_icon=page_icon, layout="wide")

    user = require_login()

    if not has_access(user, page_key):
        st.error(access_denied_message or "🔒 Access Denied — you do not have permission to view this page.")
        st.stop()

    render_sidebar(user, active_page=page_key)
    apply_dark_mode()
    render_header(header_title, header_subtitle, user)

    return user
