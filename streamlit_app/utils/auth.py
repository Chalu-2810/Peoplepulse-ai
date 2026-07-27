"""
PeoplePulse AI — Authentication
==================================
User directory and login/session handling.

Phase 4 (Enterprise Modernization Specification): extracted from
helpers.py's God Module (previously combined authentication, RBAC data,
data access, and presentation in one file). Content unchanged from the
original — this module owns exactly the authentication responsibility.

Phase 6 (EMS): DEMO_USER_SEEDS is now the single source of truth for
demo-user data (email, name, role, department, plaintext password),
resolving a confirmed 3-way duplication where this data previously
existed independently in this file's USER_DIRECTORY (hashed),
Home.py's markdown credentials table (plaintext), and
scripts/generate_password_hashes.py's DEMO_USERS list (plaintext).
USER_DIRECTORY is now derived from DEMO_USER_SEEDS rather than
hand-duplicated; Home.py and generate_password_hashes.py both import
DEMO_USER_SEEDS from here.

In production: replace USER_DIRECTORY with a DB-backed table / SSO /
Auth0 integration (see .env.example's DEMO_MODE flag). Passwords are
stored as SHA-256 hashes; demo credentials are printed on the login
page for evaluation purposes.
"""

import hashlib

import streamlit as st


def _hash(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


# Single source of truth for demo-user data. `password` is plaintext by
# design — these are publicly-documented demo credentials, displayed on
# the login page intentionally (see Home.py) — not a secret.
DEMO_USER_SEEDS = [
    {"email": "ceo@peoplepulse.ai", "name": "Victoria Chen", "role": "CEO/CHRO",
     "display_role": "CEO / CHRO", "password": "admin123", "department": None,
     "scope": "All departments, all pages"},
    {"email": "hrdirector@peoplepulse.ai", "name": "Marcus Williams", "role": "HR Director",
     "display_role": "HR Director", "password": "hrdir123", "department": None,
     "scope": "All departments"},
    {"email": "hrbp.cs@peoplepulse.ai", "name": "Priya Nair", "role": "HRBP",
     "display_role": "HRBP", "password": "hrbp123", "department": "Customer Success",
     "scope": "Customer Success only"},
    {"email": "hrbp.eng@peoplepulse.ai", "name": "Rachel Kim", "role": "HRBP",
     "display_role": "HRBP", "password": "hrbp123", "department": "Engineering",
     "scope": "Engineering only"},
    {"email": "totalrewards@peoplepulse.ai", "name": "David Osei", "role": "Total Rewards",
     "display_role": "Total Rewards", "password": "comp123", "department": None,
     "scope": "Comp & Diversity pages"},
    {"email": "admin@peoplepulse.ai", "name": "System Admin", "role": "Admin",
     "display_role": "Admin", "password": "super123", "department": None,
     "scope": "Full access + Admin Panel"},
]

USER_DIRECTORY = {
    seed["email"]: {
        "name": seed["name"],
        "role": seed["role"],
        "password_hash": _hash(seed["password"]),
        "department": seed["department"],  # None = all departments
    }
    for seed in DEMO_USER_SEEDS
}


def check_login(email: str, password: str):
    """Returns user dict if credentials valid, else None."""
    user = USER_DIRECTORY.get(email.lower().strip())
    if user and user["password_hash"] == _hash(password):
        return {**user, "email": email.lower().strip()}
    return None


def require_login():
    """Call at the top of every page. Redirects to login if not authenticated."""
    if "user" not in st.session_state or st.session_state["user"] is None:
        st.switch_page("Home.py")
        st.stop()
    return st.session_state["user"]
