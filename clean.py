from pathlib import Path
import pandas as pd

OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)
START, END, MUNIS = 2017, 2025, 257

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
uifw = uifw[uifw["year"].between(START, END)].copy()

groups = {
    "Unqualified - No findings": "Clean",
    "Unqualified - Emphasis of Matter items": "Unqualified with findings",
    "Qualified": "Bad",
    "Adverse opinion": "Bad",
    "Disclaimer of opinion": "Bad",
    "Outstanding": "Outstanding",
}
audit["audit_group"] = audit["opinion"].map(groups)

uifw["status"] = "Reported"
uifw.loc[uifw["amount"].isna(), "status"] = "Not reported"
uifw.loc[uifw["amount"] < 0, "status"] = "Suspect"
uifw.loc[uifw["amount"] == 0, "status"] = "Zero or not supplied"

# Stop if the data is not what we expect
years = END - START + 1
assert audit["audit_group"].notna().all(), "Unknown audit opinion"
assert len(audit) == MUNIS * years, "Unexpected audit row count"
assert len(uifw) == MUNIS * years * 3, "Unexpected UIFW row count"

audit[["muni_code", "muni_name", "year", "opinion", "audit_group"]].to_csv(
    OUT / "audit.csv", index=False)
uifw[["muni_code", "muni_name", "year", "spend_type", "amount", "status"]].to_csv(
    OUT / "uifw.csv", index=False)

print("Audit rows:", len(audit), "UIFW rows:", len(uifw))
print("\n", pd.crosstab(audit["year"], audit["audit_group"]))
print("\n", pd.crosstab(uifw["year"], uifw["status"]))
print("\nSuspect rows:\n", uifw[uifw["status"] == "Suspect"].to_string())