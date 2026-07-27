"""
Phase 3 (Enterprise Modernization Specification) — Data Loader Tests
========================================================================
Covers two things that had zero test coverage before this phase:

1. The pure, DB-free configuration functions (get_engine_config,
   build_connection_string, to_sql_kwargs, table_name, schema_prefix) —
   fully testable without any database, and previously untested.

2. The two-pass FK-deferred insert + bulk manager_id backfill logic,
   exercised end-to-end against a local SQLite database.

IMPORTANT LIMITATION (disclosed, not hidden): SQLite is used here as a
stand-in to validate the *logic* of the bulk-update approach (correct
final data state, correct handling of the self-referencing manager_id
FK) without requiring a live server. It is NOT one of the three
supported production engines (PostgreSQL / MySQL / MSSQL), and the
engine-specific SQL dialect strings for MySQL's `UPDATE ... JOIN` and
MSSQL's `UPDATE ... FROM ... JOIN` are NOT exercised by these tests —
only the PostgreSQL-style `UPDATE ... FROM` branch is exercised, since
SQLite (3.33+) supports that syntax. Validating the MySQL and MSSQL
branches against real server instances, per the EMS's Phase 3 Regression
Plan, still needs to happen before this script is used against a real
MySQL or MSSQL deployment.
"""

import sys
import pathlib

import pandas as pd
import pytest
from sqlalchemy import create_engine, text

PROJECT_ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import load_data as ld  # noqa: E402


# ════════════════════════════════════════════════════════════════
# Pure configuration function tests — no database required
# ════════════════════════════════════════════════════════════════

def test_get_engine_config_returns_config_for_each_supported_engine():
    for name in ("postgresql", "mysql", "mssql"):
        config = ld.get_engine_config(name)
        assert "conn_template" in config
        assert "schema" in config
        assert "table_prefix" in config


def test_get_engine_config_raises_for_unsupported_engine():
    with pytest.raises(ValueError, match="Unsupported DB_ENGINE"):
        ld.get_engine_config("oracle")


def test_table_name_matches_original_per_engine_behavior():
    # Postgres/MSSQL: no prefix (used with schema='hr'). MySQL: hr_ prefix.
    assert ld.table_name(ld.get_engine_config("postgresql"), "employee") == "employee"
    assert ld.table_name(ld.get_engine_config("mssql"), "employee") == "employee"
    assert ld.table_name(ld.get_engine_config("mysql"), "employee") == "hr_employee"


def test_to_sql_kwargs_matches_original_per_engine_behavior():
    assert ld.to_sql_kwargs(ld.get_engine_config("postgresql")) == {"schema": "hr"}
    assert ld.to_sql_kwargs(ld.get_engine_config("mssql")) == {"schema": "hr"}
    assert ld.to_sql_kwargs(ld.get_engine_config("mysql")) == {"schema": None}


def test_schema_prefix_matches_original_per_engine_behavior():
    assert ld.schema_prefix(ld.get_engine_config("postgresql")) == "hr."
    assert ld.schema_prefix(ld.get_engine_config("mssql")) == "hr."
    assert ld.schema_prefix(ld.get_engine_config("mysql")) == ""


def test_build_connection_string_respects_explicit_database_url(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg2://explicit-wins")
    config = ld.get_engine_config("postgresql")
    assert ld.build_connection_string(config) == "postgresql+psycopg2://explicit-wins"


def test_build_connection_string_builds_from_components_per_engine(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("DB_HOST", "dbhost")
    monkeypatch.setenv("DB_PORT", "5432")
    monkeypatch.setenv("DB_NAME", "testdb")
    monkeypatch.setenv("DB_USER", "testuser")
    monkeypatch.setenv("DB_PASSWORD", "testpass")

    pg_conn = ld.build_connection_string(ld.get_engine_config("postgresql"))
    assert pg_conn == "postgresql+psycopg2://testuser:testpass@dbhost:5432/testdb"

    mysql_conn = ld.build_connection_string(ld.get_engine_config("mysql"))
    assert mysql_conn == "mysql+pymysql://testuser:testpass@dbhost:5432/testdb"

    mssql_conn = ld.build_connection_string(ld.get_engine_config("mssql"))
    assert "mssql+pyodbc://testuser:testpass@dbhost:5432/testdb" in mssql_conn


# ════════════════════════════════════════════════════════════════
# End-to-end bulk-backfill logic test (SQLite stand-in — see module
# docstring for the disclosed limitation of this approach)
# ════════════════════════════════════════════════════════════════

@pytest.fixture
def sqlite_engine(tmp_path):
    db_path = tmp_path / "test_load.db"
    engine = create_engine(f"sqlite:///{db_path}")
    with engine.begin() as conn:
        conn.execute(text(
            "CREATE TABLE employee ("
            "employee_id TEXT PRIMARY KEY, employee_name TEXT, manager_id TEXT"
            ")"
        ))
    return engine


def test_two_pass_insert_and_bulk_backfill_produce_correct_manager_ids(sqlite_engine):
    """
    Exercises the exact functions used by main(): insert_employees()
    (pass 1, manager_id deferred) followed by backfill_managers() (pass
    2, bulk UPDATE...FROM). Deliberately includes a manager (EMP002)
    whose row appears AFTER their report (EMP001) in the source data —
    the scenario the two-pass design exists to handle — to confirm the
    bulk-update replacement still handles out-of-order FK references
    correctly, not just the simple in-order case.
    """
    # A config with no schema (SQLite has no 'hr' schema concept here);
    # engine_name is set to "postgresql" specifically to exercise the
    # UPDATE...FROM dialect branch, which SQLite also supports.
    config = {"schema": None, "table_prefix": "", "cascade_truncate": False,
              "conn_template": "sqlite:///{name}"}
    engine_name = "postgresql"

    load_df = pd.DataFrame({
        "employee_id": ["EMP001", "EMP002", "EMP003"],
        "employee_name": ["Alice", "Bob (manages Alice)", "Carol (no manager)"],
        "manager_id": ["EMP002", None, None],  # EMP001 reports to EMP002, who appears later
    })

    manager_lookup = ld.insert_employees(sqlite_engine, config, "employee", load_df)
    ld.backfill_managers(sqlite_engine, config, engine_name, "employee", manager_lookup)

    with sqlite_engine.connect() as conn:
        rows = dict(conn.execute(
            text("SELECT employee_id, manager_id FROM employee")
        ).fetchall())

    assert rows["EMP001"] == "EMP002"
    assert rows["EMP002"] is None
    assert rows["EMP003"] is None


def test_backfill_managers_is_a_noop_when_no_manager_ids_present(sqlite_engine):
    """If every manager_id is null, the bulk backfill should skip the
    temp-table/UPDATE entirely rather than issuing a no-op statement."""
    config = {"schema": None, "table_prefix": "", "cascade_truncate": False}
    load_df = pd.DataFrame({
        "employee_id": ["EMP001"],
        "employee_name": ["Alice"],
        "manager_id": [None],
    })
    manager_lookup = ld.insert_employees(sqlite_engine, config, "employee", load_df)
    # Should not raise even though there is nothing to backfill.
    ld.backfill_managers(sqlite_engine, config, "postgresql", "employee", manager_lookup)

    with sqlite_engine.connect() as conn:
        rows = dict(conn.execute(text("SELECT employee_id, manager_id FROM employee")).fetchall())
    assert rows["EMP001"] is None
