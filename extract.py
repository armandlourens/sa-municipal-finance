"""Download audit and UIFW data from the Municipal Money API."""

from pathlib import Path
import pandas as pd
import requests

BASE = "https://municipaldata.treasury.gov.za/api/cubes"
RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

def fetch(cube, page_size=1000):
    rows, page = [], 1
    while True:
        r = requests.get(
            f"{BASE}/{cube}/facts",
            params={"page": page, "pagesize": page_size},
            timeout=60,
        )
        r.raise_for_status()
        body = r.json()
        rows.extend(body["data"])
        if not body["data"] or len(rows) >= body["total_fact_count"]:
            break
        page += 1
    assert len(rows) == body["total_fact_count"], f"{cube}: rows missing"
    return pd.DataFrame(rows)

for cube in ["audit_opinions", "uifwexp"]:
    df = fetch(cube)
    df.to_csv(RAW / f"{cube}.csv", index=False)
    print(cube, df.shape, "duplicates:", df.duplicated().sum())