--POPULATE FACT TABLE

INSERT INTO online_retail_gold.fact_retail (
    ProductKey,
    CountryKey,
    DateKey,
    CustomerKey,
    InvoiceNo,
    Quantity,
    UnitPrice,
    IsReturn,
    DebtAdjust
)
SELECT
    p.ProductKey,
    c.CountryKey,
    d.DateKey,
    
    COALESCE(cu.CustomerKey, 1) AS CustomerKey,
    
    s."InvoiceNo",
    s."Quantity",
    s."UnitPrice",
    s."Returns" AS IsReturn,
    s."DebtAdjust"
    
    FROM online_retail_silver.online_retail s
    
  	JOIN online_retail_gold.dim_product p
    ON s."StockCode" = p.StockCode
    -- Match products using both StockCode and Description
    -- IS NOT DISTINCT FROM also matches NULL with NULL
    AND s."Description" IS NOT DISTINCT FROM p.Description
    

	JOIN online_retail_gold.dim_country c
    ON s."Country" = c.Country

	JOIN online_retail_gold.dim_date d
    ON s."InvoiceDate"::DATE = d.InvoiceDate

	LEFT JOIN online_retail_gold.dim_customers cu
    ON s."CustomerID" = cu.CustomerID;