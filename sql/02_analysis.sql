-- Analysis queries for the MunicipalFinance star schema
USE MunicipalFinance;
GO

-- Q1: What share of completed audits were modified each year?
-- Outstanding audits are left out because they have no result yet.
SELECT
    y.year_label,
    COUNT(*) AS completed_audits,
    SUM(CASE WHEN o.audit_group = 'Modified' THEN 1 ELSE 0 END) AS modified,
    CAST(100.0 * SUM(CASE WHEN o.audit_group = 'Modified' THEN 1 ELSE 0 END)
         / COUNT(*) AS DECIMAL(4,1)) AS modified_pct
FROM dbo.fact_audit AS f
JOIN dbo.dim_year    AS y ON y.year_key = f.year_key
JOIN dbo.dim_opinion AS o ON o.opinion_key = f.opinion_key
WHERE o.audit_group <> 'Outstanding'
GROUP BY y.year_label
ORDER BY y.year_label;

-- Q2: Which municipalities had a modified opinion every year?
-- A municipality with an outstanding audit in any year won't appear here,
-- so the true number could be slightly higher.
SELECT
    m.muni_code,
    m.muni_name,
    COUNT(*) AS modified_years
FROM dbo.fact_audit AS f
JOIN dbo.dim_municipality AS m ON m.muni_key = f.muni_key
JOIN dbo.dim_opinion      AS o ON o.opinion_key = f.opinion_key
WHERE o.audit_group = 'Modified'
GROUP BY m.muni_code, m.muni_name
-- Compare with the number of years loaded, so this still works next year
HAVING COUNT(*) = (SELECT COUNT(*) FROM dbo.dim_year)
ORDER BY m.muni_name;