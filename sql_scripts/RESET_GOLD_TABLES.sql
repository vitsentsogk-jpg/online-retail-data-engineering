
-- RESET GOLD TABLES

TRUNCATE TABLE
    online_retail_gold.fact_retail,
    online_retail_gold.dim_product,
    online_retail_gold.dim_country,
    online_retail_gold.dim_date,
    online_retail_gold.dim_customers
RESTART IDENTITY;
