"""
PeoplePulse AI — Shared Utilities (compatibility shim)
=========================================================
Phase 4 (Enterprise Modernization Specification): this module previously
combined five unrelated responsibilities (authentication, RBAC data,
data access, export helpers, and theming) in a single ~293-line file
with 12 dependents — a confirmed God Module in the engineering audit.

Its contents now live in focused, single-responsibility modules:

    utils/auth.py            — USER_DIRECTORY, check_login, require_login
    utils/rbac.py             — has_access
    utils/pages_registry.py   — ROLE_PAGE_ACCESS, PAGE_LABELS, PAGE_FILE_MAP
    utils/data_access.py      — DATA_DIR, load_hr_data, load_risk_predictions,
                                 filter_by_role
    utils/exports.py          — to_excel_bytes, to_pdf_bytes
    utils/theme.py            — BRAND_COLORS, CUSTOM_CSS, render_header

This file re-exports every name it previously defined so that every
existing `from utils.helpers import ...` statement across the codebase
(and `helpers.<name>` attribute access, used in
tests/test_dashboard_validation.py) continues to resolve exactly as
before, without any dependent file needing to change. New code should
prefer importing directly from the focused module above; this shim
exists for backward compatibility, not as the preferred import path
going forward.
"""

from utils.auth import USER_DIRECTORY, check_login, require_login
from utils.rbac import has_access
from utils.pages_registry import ROLE_PAGE_ACCESS, PAGE_LABELS, PAGE_FILE_MAP
from utils.data_access import DATA_DIR, load_hr_data, load_risk_predictions, filter_by_role
from utils.exports import to_excel_bytes, to_pdf_bytes
from utils.theme import BRAND_COLORS, CUSTOM_CSS, render_header

__all__ = [
    "USER_DIRECTORY", "check_login", "require_login",
    "has_access",
    "ROLE_PAGE_ACCESS", "PAGE_LABELS", "PAGE_FILE_MAP",
    "DATA_DIR", "load_hr_data", "load_risk_predictions", "filter_by_role",
    "to_excel_bytes", "to_pdf_bytes",
    "BRAND_COLORS", "CUSTOM_CSS", "render_header",
]
