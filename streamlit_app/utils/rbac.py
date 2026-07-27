"""
PeoplePulse AI — Role-Based Access Control
=============================================
Page-level authorization check.

Phase 4 (Enterprise Modernization Specification): extracted from
helpers.py's God Module. Reads the consolidated page registry
(utils/pages_registry.py) rather than a locally-defined dict.
"""

from utils.pages_registry import ROLE_PAGE_ACCESS


def has_access(user, page_key: str) -> bool:
    return page_key in ROLE_PAGE_ACCESS.get(user["role"], [])
