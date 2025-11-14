/*
This script creates the three analytical views required for the Power BI dashboard.
Run this in SSMS after the 'load_data.py' script has successfully populated the tables.
*/

USE olist_db;
GO

-- 1. Product Category Translation View
DROP VIEW IF EXISTS dbo.v_product_details;
GO

CREATE VIEW dbo.v_product_details AS
SELECT
    p.product_id,
    -- (rest of your v_product_details script)
GO

-- 2. Main "Orders" View
DROP VIEW IF EXISTS dbo.v_order_summary;
GO

CREATE VIEW dbo.v_order_summary AS
SELECT
    o.order_id,
    -- (rest of your v_order_summary script)
GO

-- 3. RFM Analysis View
DROP VIEW IF EXISTS dbo.v_customer_rfm;
GO

CREATE VIEW dbo.v_customer_rfm AS
WITH rfm_calc AS (
    -- (rest of your v_customer_rfm script)
)
SELECT
    rs.*,
    -- (rest of the SELECT statement)
FROM
    rfm_scores AS rs;
GO