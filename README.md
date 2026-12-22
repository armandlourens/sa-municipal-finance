\# South African municipal audits and irregular spending



A data pipeline using National Treasury's Municipal Money API.



\*\*Status:\*\* in progress. Next: SQL Server star schema and Power BI dashboard.



\## Question

Which municipalities keep getting poor audit results, and how much

unauthorised, irregular, fruitless and wasteful spending do they disclose?



\## How to run (Windows)

```

python -m venv .venv

.venv\\Scripts\\activate

pip install -r requirements.txt

python extract.py

python clean.py

```



\## Findings so far



A modified opinion (qualified, adverse or disclaimed) means the auditor found

material problems in the financial statements or could not get enough evidence.



\- 39% of completed audits for 2024/25 had modified opinions (100 of 255).

\- 15% were clean (39 of 255).



\## Checks against the Auditor-General's reports

\- 2022/23 and 2023/24: the counts compared match.

\- 2024/25: clean audits match; modified opinions differ by one (100 vs 99).

\- 2020/21: 24 audits still show as outstanding in the source, but most were

&#x20; finalised later, so the number of modified opinions is understated

&#x20; (93 here vs 115 published).



\## Limitations

\- Covers 2017 to 2025 (financial year-ends). Earlier years have a different

&#x20; number of municipalities and some implausible amounts.

\- Zero or blank amounts may mean no figure was supplied.

\- Rand amounts are not yet verified against audited financial statements.

\- Irregular expenditure means rules were not followed. It is not proof of

&#x20; fraud or theft.

\- 2018/19 and 2020/21 have many audits still marked outstanding in the source

&#x20; (28 and 24), so they are excluded from trend comparisons.



\## Sources

\- Data: \[Municipal Money API](https://municipaldata.treasury.gov.za/docs), National Treasury

\- 2024/25 check: \[Auditor-General's MFMA report](https://mfma-2025.agsa.co.za/pages/financial-performance-reporting)

\- 2020/21 and 2023/24 check: \[The Citizen](https://www.citizen.co.za/business/municipalities-its-time-to-hold-mayors-to-account-ag)

\- 2022/23 check: \[allAfrica](https://allafrica.com/stories/202408280046.html)



This is an independent project, not affiliated with National Treasury or the

Auditor-General.



\## Use of AI

Built with help from Claude for code and review.



© 2026 Armand Lourens. All rights reserved.

