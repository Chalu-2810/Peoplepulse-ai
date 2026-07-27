"""
PeoplePulse AI — Universal Data Loader
=========================================
Loads PeoplePulse_HR_Dataset.csv into the configured database
(PostgreSQL / MySQL / SQL Server) using SQLAlchemy, resolving
natural-key columns (Department, Location, etc.) to the surrogate
keys defined in the reference tables.

Prerequisites:
  1. Run the appropriate schema script first:
       - sql/postgresql_schema.sql  (psql -f ...)
       - sql/mysql_schema.sql
       - sql/mssql_schema.sql
  2. Configure .env with DATABASE_URL (or DB_ENGINE + DB_* components)

Usage:
    python scripts/load_data.py
    python scripts/load_data.py --csv data/PeoplePulse_HR_Dataset.csv
    python scripts/load_data.py --truncate   # wipe hr.employee before loading

Phase 3 (Enterprise Modernization Specification): this file was
decomposed from a single high-complexity main() (measured cyclomatic
complexity B9, the highest in the repository) into named, independently
reasoned-about steps, and the previous per-row manager_id UPDATE loop
(an N+1 pattern — one round trip per employee) was replaced with a
single bulk UPDATE...JOIN statement per load. No CLI flags, output
messages, or the two-pass FK-deferred insert ordering were changed —
this is a structural refactor, not a behavior change.
"""

import os
import argparse
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()


# ════════════════════════════════════════════════════════════════
# Engine configuration — single point of per-engine configuration,
# replacing the three previously-parallel branching functions
# (build_connection_string's if/elif chain, to_sql_kwargs, table_name)
# that had to be kept in sync by hand across three separate places.
# ════════════════════════════════════════════════════════════════
ENGINE_CONFIG = {
    "postgresql": {
        "conn_template": "postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{name}",
        "schema": "hr",
        "table_prefix": "",
        "cascade_truncate": True,
    },
    "mysql": {
        "conn_template": "mysql+pymysql://{user}:{pwd}@{host}:{port}/{name}",
        "schema": None,
        "table_prefix": "hr_",
        "cascade_truncate": False,
    },
    "mssql": {
        "conn_template": "mssql+pyodbc://{user}:{pwd}@{host}:{port}/{name}?driver=ODBC+Driver+18+for+SQL+Server",
        "schema": "hr",
        "table_prefix": "",
        "cascade_truncate": False,
    },
}


def get_engine_config(engine_name: str) -> dict:
    """Looks up the per-engine configuration. Raises the same
    ValueError message/behavior as the original build_connection_string's
    else-branch for an unsupported engine name."""
    if engine_name not in ENGINE_CONFIG:
        raise ValueError(f"Unsupported DB_ENGINE: {engine_name}")
    return ENGINE_CONFIG[engine_name]


def build_connection_string(config: dict) -> str:
    """Identical behavior to the original: an explicit DATABASE_URL env
    var always wins; otherwise the connection string is built from the
    engine-specific template plus the individual DB_* components (same
    defaults as before, including the shared "5432" default port across
    all engines — preserved exactly, not corrected, since changing it
    was not part of this phase's scope)."""
    explicit = os.getenv("DATABASE_URL", "").strip()
    if explicit:
        return explicit

    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "peoplepulse")
    user = os.getenv("DB_USER", "peoplepulse_app")
    pwd = os.getenv("DB_PASSWORD", "")
    return config["conn_template"].format(user=user, pwd=pwd, host=host, port=port, name=name)


def to_sql_kwargs(config: dict) -> dict:
    """MySQL has no schema namespaces — tables are prefixed (hr_employee)
    rather than namespaced (hr.employee). PostgreSQL/MSSQL use schema=."""
    return {"schema": config["schema"]}


def table_name(config: dict, base: str) -> str:
    """Returns 'employee' for Postgres/MSSQL (used with schema='hr') or
    'hr_employee' for MySQL (no schema, prefixed table name)."""
    return f"{config['table_prefix']}{base}"


def schema_prefix(config: dict) -> str:
    """Returns 'hr.' for Postgres/MSSQL or '' for MySQL, for use in raw
    SQL strings that can't rely on SQLAlchemy's schema= kwarg."""
    return f"{config['schema']}." if config["schema"] else ""


# ════════════════════════════════════════════════════════════════
# Decomposed pipeline steps (previously all inline in one main())
# ════════════════════════════════════════════════════════════════

def connect(engine_name: str, config: dict):
    """Builds the connection string and SQLAlchemy engine for the
    configured database. Returns (engine, conn_str) so callers can print
    a sanitized connection target without re-deriving it."""
    conn_str = build_connection_string(config)
    engine = create_engine(conn_str)
    return engine, conn_str


def load_source_csv(csv_path: str) -> pd.DataFrame:
    """Loads and lightly normalizes the source CSV (Exit_Reason nulls),
    identical to the original inline logic."""
    df = pd.read_csv(csv_path)
    df["Exit_Reason"] = df["Exit_Reason"].fillna("N/A")
    return df


def fetch_reference_maps(conn, config: dict, engine_name: str) -> dict:
    """Fetches department/location/recruitment-source natural-key ->
    surrogate-key maps, identical to the original inline SELECTs."""
    prefix = schema_prefix(config)
    t_dept = table_name(config, "ref_department")
    t_loc = table_name(config, "ref_location")
    t_src = table_name(config, "ref_recruitment_source")

    dept_map = dict(conn.execute(text(f"SELECT department_name, department_id FROM {prefix}{t_dept}")).fetchall())
    loc_map = dict(conn.execute(text(f"SELECT location_name, location_id FROM {prefix}{t_loc}")).fetchall())
    src_map = dict(conn.execute(text(f"SELECT source_name, source_id FROM {prefix}{t_src}")).fetchall())
    return {"department": dept_map, "location": loc_map, "recruitment_source": src_map}


def validate_references(df: pd.DataFrame, ref_maps: dict) -> None:
    """Raises a ValueError listing exactly which reference values are
    missing, identical to the original inline validation — this is the
    one existing validation pattern in the file and was left unchanged
    in wording and behavior, only extracted into its own function."""
    missing_depts = set(df["Department"].unique()) - set(ref_maps["department"].keys())
    missing_locs = set(df["Location"].unique()) - set(ref_maps["location"].keys())
    missing_srcs = set(df["Recruitment_Source"].unique()) - set(ref_maps["recruitment_source"].keys())
    if missing_depts or missing_locs or missing_srcs:
        raise ValueError(
            f"Reference data mismatch — run the schema script's seed section first.\n"
            f"Missing departments: {missing_depts}\nMissing locations: {missing_locs}\n"
            f"Missing sources: {missing_srcs}"
        )


def truncate_if_requested(conn, config: dict, engine_name: str, requested: bool) -> None:
    """Wipes hr.employee (and dependent flight_risk_score rows) if
    --truncate was passed, identical to the original inline logic
    (CASCADE on Postgres, DELETE elsewhere)."""
    if not requested:
        return
    prefix = schema_prefix(config)
    t_employee = table_name(config, "employee")
    t_frs = table_name(config, "flight_risk_score")

    print(f"Truncating {prefix}{t_employee} (and dependent flight_risk_score rows)...")
    if config["cascade_truncate"]:
        conn.execute(text(f"TRUNCATE TABLE {prefix}{t_frs} CASCADE"))
        conn.execute(text(f"TRUNCATE TABLE {prefix}{t_employee} CASCADE"))
    else:
        conn.execute(text(f"DELETE FROM {prefix}{t_frs}"))
        conn.execute(text(f"DELETE FROM {prefix}{t_employee}"))
    conn.commit()


def build_load_dataframe(df: pd.DataFrame, ref_maps: dict) -> pd.DataFrame:
    """Builds the load-ready dataframe with resolved FKs, identical
    column-by-column mapping to the original inline dict literal."""
    return pd.DataFrame({
        "employee_id":          df["Employee_ID"],
        "employee_name":        df["Employee_Name"],
        "age":                  df["Age"],
        "gender":               df["Gender"],
        "department_id":        df["Department"].map(ref_maps["department"]),
        "job_role":             df["Job_Role"],
        "job_level":            df["Job_Level"],
        "manager_id":           df["Manager_ID"],
        "location_id":          df["Location"].map(ref_maps["location"]),
        "work_mode":            df["Work_Mode"],
        "years_at_company":     df["Years_At_Company"],
        "salary":               df["Salary"],
        "bonus":                df["Bonus"],
        "recruitment_source_id": df["Recruitment_Source"].map(ref_maps["recruitment_source"]),
        "performance_rating":   df["Performance_Rating"],
        "performance_label":    df["Performance_Label"],
        "attendance_pct":       df["Attendance_Pct"],
        "training_hours":       df["Training_Hours"],
        "engagement_score":     df["Engagement_Score"],
        "satisfaction_score":   df["Satisfaction_Score"],
        "promotions":           df["Promotions"],
        "leave_count":          df["Leave_Count"],
        "attrition":            df["Attrition"],
        "exit_reason":          df["Exit_Reason"].replace("N/A", None),
    })


def insert_employees(engine, config: dict, t_employee: str, load_df: pd.DataFrame) -> pd.DataFrame:
    """
    Inserts employees with manager_id deferred to NULL (pass 1 of the
    two-pass FK-safe insert). Returns the manager_lookup dataframe for
    backfill_managers() to consume in pass 2.

    IMPORTANT: this two-pass design (insert all rows with manager_id=NULL,
    then backfill) is preserved exactly from the original — it exists to
    satisfy the self-referencing manager_id FK, since managers may appear
    later in the source file than their reports. Only the pass-2
    mechanism (below) changed, not this ordering.
    """
    sql_kwargs = to_sql_kwargs(config)
    load_df_pass1 = load_df.drop(columns=["manager_id"])
    manager_lookup = load_df[["employee_id", "manager_id"]].copy()

    print(f"Inserting {len(load_df_pass1):,} employees (pass 1, manager_id deferred)...")
    load_df_pass1.to_sql(t_employee, engine, if_exists="append", index=False,
                          method="multi", chunksize=500, **sql_kwargs)
    return manager_lookup


def backfill_managers(engine, config: dict, engine_name: str, t_employee: str,
                       manager_lookup: pd.DataFrame) -> None:
    """
    Bulk-backfills manager_id (pass 2 of the two-pass FK-safe insert).

    Phase 3 (EMS): replaces the previous per-row `for _, row in
    manager_lookup.iterrows(): conn.execute(UPDATE ... WHERE employee_id
    = :emp)` loop — one round trip per employee (confirmed N+1 pattern,
    the highest-priority performance finding in the original audit) —
    with a single bulk UPDATE...JOIN statement against a temporary
    staging table, regardless of employee count. The statement is
    engine-specific because SQL's bulk-update-via-join syntax is not
    portable across Postgres/MySQL/MSSQL, but the *rows updated* and
    *final data state* are identical to the original loop's result.
    """
    to_backfill = manager_lookup.dropna(subset=["manager_id"])
    if to_backfill.empty:
        return

    prefix = schema_prefix(config)
    tmp_table = "tmp_manager_backfill"

    with engine.begin() as update_conn:
        to_backfill.to_sql(tmp_table, update_conn, if_exists="replace",
                            index=False, method="multi", chunksize=500)

        if engine_name == "mysql":
            stmt = text(
                f"UPDATE {prefix}{t_employee} e "
                f"JOIN {tmp_table} t ON e.employee_id = t.employee_id "
                f"SET e.manager_id = t.manager_id"
            )
        elif engine_name == "mssql":
            stmt = text(
                f"UPDATE e SET e.manager_id = t.manager_id "
                f"FROM {prefix}{t_employee} e "
                f"JOIN {tmp_table} t ON e.employee_id = t.employee_id"
            )
        else:  # postgresql
            stmt = text(
                f"UPDATE {prefix}{t_employee} "
                f"SET manager_id = t.manager_id "
                f"FROM {tmp_table} t WHERE {prefix}{t_employee}.employee_id = t.employee_id"
            )

        print("Updating manager_id (pass 2, single bulk statement)...")
        update_conn.execute(stmt)
        update_conn.execute(text(f"DROP TABLE {tmp_table}"))


def main():
    parser = argparse.ArgumentParser(description="Load PeoplePulse HR dataset into the database")
    parser.add_argument("--csv", default="data/PeoplePulse_HR_Dataset.csv")
    parser.add_argument("--truncate", action="store_true", help="Truncate hr.employee before loading")
    args = parser.parse_args()

    engine_name = os.getenv("DB_ENGINE", "postgresql").lower()
    config = get_engine_config(engine_name)
    engine, conn_str = connect(engine_name, config)
    print(f"Connecting to: {conn_str.split('@')[-1]}")

    df = load_source_csv(args.csv)
    print(f"Loaded CSV: {df.shape[0]:,} rows x {df.shape[1]} columns")

    t_employee = table_name(config, "employee")

    with engine.connect() as conn:
        ref_maps = fetch_reference_maps(conn, config, engine_name)
        validate_references(df, ref_maps)
        truncate_if_requested(conn, config, engine_name, args.truncate)
        load_df = build_load_dataframe(df, ref_maps)
        manager_lookup = insert_employees(engine, config, t_employee, load_df)

    backfill_managers(engine, config, engine_name, t_employee, manager_lookup)

    print("\n✅ Data load complete.")
    print("   Run sql/validation/run_validation.sql to verify row counts and referential integrity.")


if __name__ == "__main__":
    main()
