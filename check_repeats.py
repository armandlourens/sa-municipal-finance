"""Find UIFW amounts that appear more than once for the same municipality."""

import pandas as pd

# Use the raw data, because a repeated figure may come from before 2017
df = pd.read_csv("data/raw/uifwexp.csv").rename(columns={
    "demarcation.code": "muni_code",
    "demarcation.label": "muni_name",
    "financial_year_end.year": "year",
    "item.code": "spend_type",
})

# Ignore small amounts, which could match by chance
df = df[df["amount"] > 100_000]

# The same large amount twice in one municipality is probably a capture error
repeats = df[df.duplicated(["muni_code", "amount"], keep=False)]
repeats = repeats.sort_values(["muni_code", "amount", "year"])

print("Rows with a repeated amount:", len(repeats), "of", len(df))
print("Municipalities affected:", repeats["muni_code"].nunique())
print("\nBy year:\n", repeats.groupby("year").size())
print("\nLargest repeats:")
cols = ["muni_name", "year", "spend_type", "amount"]
print(repeats.nlargest(30, "amount")[cols].to_string(index=False))