"""Check the raw data for gaps, duplicates and unusual amounts."""

import pandas as pd

audit = pd.read_csv("data/raw/audit_opinions.csv")
uifw = pd.read_csv("data/raw/uifwexp.csv")
year = "financial_year_end.year"
muni = "demarcation.code"

for name, df in [("AUDIT", audit), ("UIFW", uifw)]:
    print(f"\n=== {name} ===")
    print("Municipalities:", df[muni].nunique())
    print("Missing values:\n", df.isna().sum())
    print("Rows per year:\n", df[year].value_counts().sort_index())

print("\nOpinions:\n", audit["opinion.label"].value_counts(dropna=False))
print("\nSpending types:\n", uifw["item.label"].value_counts(dropna=False))
print("\nNegative amounts:", (uifw["amount"] < 0).sum())
print("Zero amounts:", (uifw["amount"] == 0).sum())
print("\nRepeated audit keys:", audit.duplicated([muni, year]).sum())
print("Repeated UIFW keys:", uifw.duplicated([muni, year, "item.code"]).sum())
print("\nIn audit only:", sorted(set(audit[muni]) - set(uifw[muni])))
print("In UIFW only:", sorted(set(uifw[muni]) - set(audit[muni])))
print("\nLargest amounts:\n", uifw.nlargest(10, "amount").to_string())