"""Load the cleaned CSV files into the SQL Server star schema.

Run sql/01_create_schema.sql first. It is safe to run this more than once,
because it replaces the existing data each time.
"""

import pandas as pd
import pyodbc
from sqlalchemy import URL, create_engine, text

SERVER = r"localhost\SQLEXPRESS"
DATABASE = "MunicipalFinance"

# Use the newest SQL Server driver installed on this computer
drivers = [d for d in pyodbc.drivers()
           if d.startswith("ODBC Driver") and d.endswith("for SQL Server")]
assert drivers, f"No suitable driver found. Installed: {pyodbc.drivers()}"

# No username is given, so this signs in with your Windows account
engine = create_engine(URL.create(
    "mssql+pyodbc",
    host=SERVER,
    database=DATABASE,
    query={"driver": max(drivers), "TrustServerCertificate": "yes"},
))

audit = pd.read_csv("data/processed/audit.csv")
uifw = pd.read_csv("data/processed/uifw.csv")

# Store "no amount" as NULL, so it can't pull averages down as if it were R0
uifw["amount"] = uifw["amount"].mask(uifw["status"] == "No amount recorded")

# Build the dimensions: one row per distinct value
munis = audit[["muni_code", "muni_name"]].drop_duplicates()
years = audit[["year"]].drop_duplicates().rename(columns={"year": "year_end"})
years["year_label"] = [f"{y - 1}/{str(y)[2:]}" for y in years["year_end"]]
opinions = audit[["opinion", "audit_group"]].drop_duplicates()
spend_types = uifw[["spend_type"]].drop_duplicates()

# Everything in this block succeeds together or is undone together
with engine.begin() as conn:
    # Clear old rows, facts first because they reference the dimensions
    for table in ["fact_uifw", "fact_audit", "dim_spend_type",
                  "dim_opinion", "dim_year", "dim_municipality"]:
        conn.execute(text(f"DELETE FROM {table}"))

    munis.to_sql("dim_municipality", conn, if_exists="append", index=False)
    years.to_sql("dim_year", conn, if_exists="append", index=False)
    opinions.to_sql("dim_opinion", conn, if_exists="append", index=False)
    spend_types.to_sql("dim_spend_type", conn, if_exists="append", index=False)

    # Read back the keys that SQL Server generated
    muni_keys = pd.read_sql(
        text("SELECT muni_key, muni_code FROM dim_municipality"), conn)
    year_keys = pd.read_sql(
        text("SELECT year_key, year_end AS year FROM dim_year"), conn)
    opinion_keys = pd.read_sql(
        text("SELECT opinion_key, opinion FROM dim_opinion"), conn)
    type_keys = pd.read_sql(
        text("SELECT spend_type_key, spend_type FROM dim_spend_type"), conn)

    # Swap the codes and names in the facts for those keys
    fact_audit = (audit.merge(muni_keys, on="muni_code")
                       .merge(year_keys, on="year")
                       .merge(opinion_keys, on="opinion"))
    fact_uifw = (uifw.merge(muni_keys, on="muni_code")
                     .merge(year_keys, on="year")
                     .merge(type_keys, on="spend_type"))

    fact_audit[["muni_key", "year_key", "opinion_key"]].to_sql(
        "fact_audit", conn, if_exists="append", index=False)
    fact_uifw[["muni_key", "year_key", "spend_type_key", "amount", "status"]
              ].to_sql("fact_uifw", conn, if_exists="append", index=False)

    # Check that every row arrived. A mismatch cancels the whole load.
    expected = {
        "dim_municipality": 257, "dim_year": 9, "dim_opinion": 6,
        "dim_spend_type": 3, "fact_audit": len(audit), "fact_uifw": len(uifw),
    }
    for table, rows in expected.items():
        loaded = conn.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar()
        assert loaded == rows, f"{table}: expected {rows}, loaded {loaded}"
        print(f"{table}: {loaded} rows")

print("Load complete")