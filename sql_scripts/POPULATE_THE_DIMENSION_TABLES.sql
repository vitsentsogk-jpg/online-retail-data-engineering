--POPULATE THE DIMENSION TABLES

--data INSERT COUNTRY DATA
INSERT INTO online_retail_gold.dim_country (
country
)
SELECT DISTINCT "Country"
FROM online_retail_silver.online_retail;

-- INSERT UNKNOWN CUSTOMER FIRST

INSERT INTO online_retail_gold.dim_customers (
    CustomerID
)
VALUES (NULL);

-- INSERT ALL OTHER CUSTOMERS

INSERT INTO online_retail_gold.dim_customers (
    CustomerID
)
SELECT DISTINCT "CustomerID"
FROM online_retail_silver.online_retail
WHERE "CustomerID" IS NOT NULL;

--INSERT DATE DATA
INSERT INTO online_retail_gold.dim_date (
invoicedate 
)
SELECT DISTINCT "InvoiceDate"::DATE --cast to make it date
FROM online_retail_silver.online_retail;


--INSERT PRODUCT DATA
INSERT INTO online_retail_gold.dim_product (
stockcode, description
)
SELECT DISTINCT "StockCode", "Description"
FROM online_retail_silver.online_retail;
