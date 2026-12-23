-- Star schema for South African municipal audits and UIFW spending
-- UIFW = unauthorised, irregular, fruitless and wasteful expenditure

IF DB_ID('MunicipalFinance') IS NULL
    CREATE DATABASE MunicipalFinance;
GO
USE MunicipalFinance;
GO

-- Remove old tables so this script can be rerun from scratch.
-- Fact tables go first, because they reference the dimensions.
-- Warning: this deletes any loaded data, so run load.py afterwards.
DROP TABLE IF EXISTS fact_uifw;
DROP TABLE IF EXISTS fact_audit;
DROP TABLE IF EXISTS dim_spend_type;
DROP TABLE IF EXISTS dim_opinion;
DROP TABLE IF EXISTS dim_year;
DROP TABLE IF EXISTS dim_municipality;

-- One row per municipality
CREATE TABLE dim_municipality (
    muni_key  INT IDENTITY(1,1) PRIMARY KEY,
    muni_code VARCHAR(10)   NOT NULL UNIQUE,  -- Treasury's code, e.g. TSH
    muni_name NVARCHAR(100) NOT NULL
);

-- One row per financial year
CREATE TABLE dim_year (
    year_key   INT IDENTITY(1,1) PRIMARY KEY,
    year_end   INT     NOT NULL UNIQUE,  -- year it ends, e.g. 2025
    year_label CHAR(7) NOT NULL          -- e.g. 2024/25
);

-- One row per audit opinion
CREATE TABLE dim_opinion (
    opinion_key INT IDENTITY(1,1) PRIMARY KEY,
    opinion     VARCHAR(50) NOT NULL UNIQUE,  -- full wording from Treasury
    audit_group VARCHAR(50) NOT NULL          -- e.g. Clean or Modified
);

-- One row per type of spending
CREATE TABLE dim_spend_type (
    spend_type_key INT IDENTITY(1,1) PRIMARY KEY,
    spend_type     VARCHAR(50) NOT NULL UNIQUE  -- e.g. Irregular Expenditure
);

-- One row per municipality per year: its audit result
CREATE TABLE fact_audit (
    muni_key    INT NOT NULL REFERENCES dim_municipality(muni_key),
    year_key    INT NOT NULL REFERENCES dim_year(year_key),
    opinion_key INT NOT NULL REFERENCES dim_opinion(opinion_key),
    CONSTRAINT pk_fact_audit PRIMARY KEY (muni_key, year_key)
);

-- One row per municipality per year per spending type
CREATE TABLE fact_uifw (
    muni_key       INT NOT NULL REFERENCES dim_municipality(muni_key),
    year_key       INT NOT NULL REFERENCES dim_year(year_key),
    spend_type_key INT NOT NULL REFERENCES dim_spend_type(spend_type_key),
    amount         DECIMAL(18,2) NULL,    -- rands, as disclosed that year
    status         VARCHAR(30) NOT NULL,  -- e.g. Reported
        CONSTRAINT pk_fact_uifw PRIMARY KEY (muni_key, year_key, spend_type_key)
);