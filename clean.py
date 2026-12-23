"""Clean the raw audit and UIFW data and save it to data/processed.

UIFW = unauthorised, irregular, fruitless and wasteful expenditure.
"""
from pathlib import Path
import pandas as pd

OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

# Start at 2017: the number of municipalities is stable at 257 from this year
START, END, MUNIS = 2017, 2025, 257
# Spending starts later: up to 2018, many amounts in the source are repeated
# under a different type and year (see check_repeats.py)
UIFW_START = 2019

# Replace the API's field names with shorter ones
names = {
    "demarcation.code": "muni_code",
    "demarcation.label": "muni_name",
    "financial_year_end.year": "year",
    "opinion.label": "opinion",
    "item.label": "spend_type",
}
audit = pd.read_csv("data/raw/audit_opinions.csv").rename(columns=names)
uifw = pd.read_csv("data/raw/uifwexp.csv").rename(columns=names)

audit = audit[audit["year"].between(START, END)].copy()
uifw = uifw[uifw["year"].between(UIFW_START, END)].copy()

# "Modified" is the Auditor-General's term for qualified, adverse and
# disclaimed opinions. "Outstanding" audits have no result yet, so leave
# them out when calculating percentages.
groups = {
    "Unqualified - No findings": "Clean",
    "Unqualified - Emphasis of Matter items": "Unqualified with findings",
    "Qualified": "Modified",
    "Adverse opinion": "Modified",
    "Disclaimer of opinion": "Modified",
    "Outstanding": "Outstanding",
}
audit["audit_group"] = audit["opinion"].map(groups)

# Treasury's docs say 0 or blank can mean no figure was supplied,
# so neither is treated as proof of zero spending
uifw["status"] = "Reported"
no_amount = uifw["amount"].isna() | (uifw["amount"] == 0)
uifw.loc[no_amount, "status"] = "No amount recorded"
uifw.loc[uifw["amount"] < 0, "status"] = "Suspect"

# Stop if the source data has changed in a way we don't expect
years = END - START + 1
assert audit["audit_group"].notna().all(), "Unknown audit opinion"
assert len(audit) == MUNIS * years, "Unexpected audit row count"
uifw_years = END - UIFW_START + 1
assert len(uifw) == MUNIS * uifw_years * 3, "Unexpected UIFW row count"

# Stop if large repeated amounts ever show up in the years we use
large = uifw[uifw["amount"] > 100_000]
assert not large.duplicated(["muni_code", "amount"]).any(), "Repeated amounts"

audit[["muni_code", "muni_name", "year", "opinion", "audit_group"]].to_csv(
    OUT / "audit.csv", index=False)
uifw[["muni_code", "muni_name", "year", "spend_type", "amount", "status"]].to_csv(
    OUT / "uifw.csv", index=False)

# Print summaries so each run can be checked by eye
print("Audit rows:", len(audit), "UIFW rows:", len(uifw))
print("\n", pd.crosstab(audit["year"], audit["audit_group"]))
print("\n", pd.crosstab(uifw["year"], uifw["status"]))