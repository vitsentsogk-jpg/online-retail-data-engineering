--CREATING THE FACT TABLE

CREATE TABLE  IF NOT EXISTS online_retail_gold.fact_retail (
	RetailKey SERIAL PRIMARY KEY,

    ProductKey INT,
    CountryKey INT,
    DateKey INT,
    CustomerKey INT,
    
	InvoiceNo VARCHAR(20),
	
	Quantity INT,
    UnitPrice NUMERIC(10, 2),
    
    IsReturn BOOLEAN,
    DebtAdjust BOOLEAN,
    
   	CONSTRAINT fk_product
    	FOREIGN KEY (ProductKey)
    	REFERENCES online_retail_gold.dim_product(ProductKey),

   	CONSTRAINT fk_country
        FOREIGN KEY (CountryKey)
        REFERENCES online_retail_gold.dim_country(CountryKey),

    CONSTRAINT fk_date
        FOREIGN KEY (DateKey)
        REFERENCES online_retail_gold.dim_date(DateKey),

    CONSTRAINT fk_customer
        FOREIGN KEY (CustomerKey)
        REFERENCES online_retail_gold.dim_customers(CustomerKey)
);