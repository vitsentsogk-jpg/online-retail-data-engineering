
-- DATA QUALITY VALIDATION

SELECT
    (
        SELECT COUNT(*)
        FROM online_retail_silver.online_retail
    ) AS silver_rows,

    (
        SELECT COUNT(*)
        FROM online_retail_gold.fact_retail
    ) AS gold_rows,

    (
        SELECT COUNT(*)
        FROM online_retail_gold.fact_retail
        WHERE ProductKey IS NULL
           OR CountryKey IS NULL
           OR DateKey IS NULL
           OR CustomerKey IS NULL
    ) AS null_foreign_keys,

    (
        SELECT COUNT(*)
        FROM online_retail_gold.fact_retail
        WHERE (Quantity < 0 AND IsReturn = FALSE)
           OR (UnitPrice < 0 AND DebtAdjust = FALSE)
    ) AS incorrect_records;