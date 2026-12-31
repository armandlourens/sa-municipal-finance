# South African municipal audits and irregular spending

A data pipeline and Power BI dashboard using National Treasury's Municipal
Money API.

**Status:** pipeline, database and first dashboard page complete.

![Dashboard of municipal audit results](images/dashboard.png)

## Question
Which municipalities keep getting poor audit results, and how much
unauthorised, irregular, fruitless and wasteful spending do they disclose?

## How to run (Windows)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python extract.py
python clean.py
```

Then run `sql/01_create_schema.sql` in SSMS (SQL Server Express) and load the
data with `python load.py`. Open `municipal_audits.pbix` in Power BI Desktop to
see the dashboard.

## Findings so far
A modified opinion (qualified, adverse or disclaimed) means the auditor found
material problems in the financial statements or could not get enough evidence.

- 39% of completed audits for 2024/25 had modified opinions (100 of 255).
- 15% were clean (39 of 255).
- 32 of 257 municipalities (about 1 in 8) had a modified opinion in all nine
  years from 2016/17 to 2024/25.

## Checks against the Auditor-General's reports
- 2022/23 and 2023/24: the counts compared match.
- 2024/25: clean audits match; modified opinions differ by one (100 vs 99).
- 2020/21: 24 audits still show as outstanding in the source, but most were
  finalised later, so the number of modified opinions is understated
  (93 here vs 115 published).

## Limitations
- Audit results cover 2017 to 2025 (financial year-ends). Earlier years have a
  different number of municipalities.
- 2018/19 and 2020/21 have many audits still marked outstanding in the source
  (28 and 24), so treat those two years in the trend chart with caution.
- Spending covers 2019 to 2025. Up to 2018, 1,225 of the amounts above R100,000
  (across 242 municipalities) appear more than once under a different type or
  year in the source, and it is unclear which copy is correct. See
  `check_repeats.py`.
- Spending amounts are as disclosed each year. For Tshwane, this includes older
  spending only identified that year, so a spike may not be new spending.
- Only Tshwane's irregular expenditure has been checked against audited
  figures so far (2020/21 and 2024/25 match to within R1).
- Zero or blank amounts may mean no figure was supplied.
- Irregular expenditure means rules were not followed. It is not proof of
  fraud or theft.

## Sources
- Data: [Municipal Money API](https://municipaldata.treasury.gov.za/docs), National Treasury
- 2024/25 check: [Auditor-General's MFMA report](https://mfma-2025.agsa.co.za/pages/financial-performance-reporting)
- 2020/21 and 2023/24 check: [The Citizen](https://www.citizen.co.za/business/municipalities-its-time-to-hold-mayors-to-account-ag)
- 2022/23 check: [allAfrica](https://allafrica.com/stories/202408280046.html)
- Tshwane 2024/25 check: [audited financial statements](https://lg.treasury.gov.za/supportingdocs/TSH/TSH_Audited%20Annual%20Financial%20Statement_2025_Y_20260223T113154Z_tsakanin.pdf)
- Tshwane 2020/21 check: [audited annual report](https://www.scribd.com/document/778204809/11-Errata-Audited-Annual-Report-for-City-of-Tshwane)

This is an independent project, not affiliated with National Treasury or the
Auditor-General.

## Use of AI
Built with help from Claude for code and review.

© 2026 Armand Lourens. All rights reserved.