"""
PeoplePulse AI — Password Hash Generator
==========================================
Generates SHA-256 hashes for the demo user passwords, matching the
algorithm used in streamlit_app/utils/auth.py (`_hash()` function).

Usage:
    python scripts/generate_password_hashes.py
    python scripts/generate_password_hashes.py --password "MyNewPassword123"

With no arguments, prints hashes for all 5 demo passwords and ready-to-paste
SQL INSERT statements for hr.app_user (matches sql/postgresql_schema.sql).

Phase 6 (Enterprise Modernization Specification): demo-user data
(email, name, password, role, department) previously existed
independently here as DEMO_USERS, resolving a confirmed 3-way
duplication (also present in helpers.py's USER_DIRECTORY and Home.py's
credentials table). Now imported from streamlit_app/utils/auth.py's
DEMO_USER_SEEDS, the single source of truth established in Phase 4/6.
"""

import hashlib
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "streamlit_app"))
from utils.auth import DEMO_USER_SEEDS


def hash_password(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description="Generate SHA-256 password hashes")
    parser.add_argument("--password", help="Generate hash for a single custom password")
    args = parser.parse_args()

    if args.password:
        print(f"Password: {args.password}")
        print(f"SHA-256:  {hash_password(args.password)}")
        return

    print("=" * 70)
    print("DEMO USER PASSWORD HASHES")
    print("=" * 70)
    for seed in DEMO_USER_SEEDS:
        print(f"{seed['email']:32s} | {seed['password']:10s} -> {hash_password(seed['password'])}")

    print("\n" + "=" * 70)
    print("READY-TO-PASTE SQL (PostgreSQL / hr.app_user)")
    print("=" * 70)
    for seed in DEMO_USER_SEEDS:
        email, name, pw, role, dept = seed["email"], seed["name"], seed["password"], seed["role"], seed["department"]
        h = hash_password(pw)
        if dept:
            print(f"""INSERT INTO hr.app_user (email, full_name, password_hash, role, department_id)
SELECT '{email}', '{name}', '{h}', '{role}', department_id
FROM hr.ref_department WHERE department_name='{dept}';
""")
        else:
            print(f"""INSERT INTO hr.app_user (email, full_name, password_hash, role, department_id)
VALUES ('{email}', '{name}', '{h}', '{role}', NULL);
""")


if __name__ == "__main__":
    main()
