--creating silver schema to process cleaned data
CREATE SCHEMA IF NOT EXISTS online_retail_silver;
--creating gold schema to crate fact and dim tables
CREATE SCHEMA IF NOT EXISTS online_retail_gold;