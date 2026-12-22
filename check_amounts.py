"""Test whether UIFW amounts look yearly or cumulative."""

import pandas as pd

df = pd.read_csv("data/processed/uifw.csv")
irr = df[df["spend_type"] == "Irregular Expenditure"]
wide = irr.pivot(index="muni_name", columns="year", values="amount")

# Running balances would climb steadily; yearly amounts would jump around
print("Irregular expenditure, R million (10 largest in 2025)")
print((wide.nlargest(10, 2025) / 1e6).round(0).to_string())

df = df.sort_values(["muni_code", "spend_type", "year"])
# An amount identical to the year before could be a copied figure
prev = df.groupby(["muni_code", "spend_type"])["amount"].shift()
same = df[(df["amount"] > 0) & (df["amount"] == prev)]
print("\nExact same amount as the year before:", len(same))
print(same.groupby("year").size())