# sa-municipal-finance

Data pipeline and Power BI dashboard on South African municipal audits and irregular spending, using National Treasury open data.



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

\- 39% of completed audits for 2024/25 had modified opinions (100 of 255).

\- 15% were clean (39 of 255).



\## Checks against the Auditor-General's reports

\- 2022/23 and 2023/24: the counts compared match.

\- 2024/25: clean audits match; modified opinions differ by one (100 vs 99).

\- 2020/21: 24 audits still show as outstanding in the source but were

&#x20; finalised later, so this year is understated.



\## Limitations

\- Covers 2017 to 2025 (financial year-ends). Earlier years have a different

&#x20; number of municipalities and some implausible amounts.

\- Zero or blank amounts may mean no figure was supplied.

\- Rand amounts are not yet verified against audited financial statements.

\- Irregular expenditure means rules were not followed. It is not proof of

&#x20; fraud or theft.



\## Use of AI

Built with help from Claude for code and review.



© 2026 Armand Lourens. All rights reserved.

