-- CREATE DIMENSION TABLES

CREATE TABLE IF NOT EXISTS online_retail_gold.dim_product (
    ProductKey SERIAL PRIMARY KEY,
    StockCode VARCHAR(50),
    Description TEXT
);

CREATE TABLE IF NOT EXISTS online_retail_gold.dim_country (
    CountryKey SERIAL PRIMARY KEY,
    Country VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS online_retail_gold.dim_date (
    DateKey SERIAL PRIMARY KEY,
    InvoiceDate TIMESTAMP
);

CREATE TABLE IF NOT EXISTS online_retail_gold.dim_customers (
    CustomerKey SERIAL PRIMARY KEY,
    CustomerID INT
);
