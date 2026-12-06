# Project Design – Online Retail Data Engineering Pipeline

## 1. Project Objective

The objective of this project is to design and implement an end-to-end ETL pipeline that processes retail transaction data and transforms it into an analytical data warehouse.

The pipeline extracts data from a CSV source, performs data cleaning and transformation using Python and Pandas, loads the processed data into PostgreSQL, and creates a dimensional model for analytical queries.

The entire workflow can be executed using a single Python command.

## 2. Dataset Description

**Dataset:** Online Retail Dataset  
**Source:** [Kaggle – Online Retail Dataset](https://www.kaggle.com/datasets/ulrikthygepedersen/online-retail-dataset)

The original dataset contains:

- 541,909 records
- 8 columns

The dataset includes retail transaction information such as invoice numbers, product codes, descriptions, quantities, unit prices, invoice dates, customer IDs, and countries.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline orchestration and ETL |
| Pandas | Data extraction and transformation |
| PostgreSQL | Relational database and data warehouse |
| SQLAlchemy | Database connectivity |
| Psycopg2 | PostgreSQL driver |
| Python-dotenv | Environment variable management |
| SQL | Database creation, transformations and validation |

## 4. Data Architecture

The project follows a three-layer data architecture.

### Source Layer

The original CSV file is stored locally in:

`data/source/online_retail.csv`

This is the starting point of the pipeline.

### Silver Layer

Schema: `online_retail_silver`

Table: `online_retail`

The Silver layer contains the cleaned and transformed transaction data.

Transformations include:

- Parsing invoice dates.
- Standardizing the CustomerID data type.
- Identifying returned transactions.
- Identifying debt adjustments.
- Removing duplicate records.

### Gold Layer

Schema: `online_retail_gold`

The Gold layer contains the dimensional data warehouse.

It consists of one fact table and four dimension tables:

- `fact_retail`
- `dim_product`
- `dim_country`
- `dim_date`
- `dim_customers`

The fact table stores transaction-level data and references the dimension tables through foreign keys.

## 5. ETL Process

### Step 1 – Extract

The extraction module reads the original CSV file using Pandas.

The extracted dataset contains 541,909 records.

### Step 2 – Transform

The transformation module performs the following operations:

1. Converts `InvoiceDate` into datetime format.
2. Converts `CustomerID` into a nullable integer type.
3. Identifies returned transactions using `Quantity < 0`.
4. Identifies debt adjustments using `UnitPrice < 0`.
5. Removes duplicate records.

After transformation, the dataset contains 536,641 records.

### Step 3 – Load Silver

The transformed DataFrame is loaded into PostgreSQL:

`online_retail_silver.online_retail`

The Silver table is replaced during each pipeline execution.

### Step 4 – Create Gold Tables

The pipeline executes the SQL scripts responsible for creating the Gold dimension and fact tables.

### Step 5 – Gold Full Refresh

The Gold layer uses a full-refresh strategy.

The pipeline:

1. Truncates the existing Gold tables.
2. Resets their identity sequences.
3. Populates the dimension tables.
4. Populates the fact table using SQL joins.

This approach ensures that the Gold layer is rebuilt from the latest Silver data whenever the pipeline runs.

### Step 6 – Data Quality Validation

After loading Gold, the pipeline automatically executes SQL validation checks.

The validation process checks:

- Silver and Gold record counts.
- NULL foreign key values.
- Consistency of return and debt adjustment indicators.

If a validation check fails, the pipeline raises an exception and reports the failure through logging.

## 6. Database Design

### Fact Table: fact_retail

The fact table stores individual retail transaction records.

Main columns:

- `RetailKey`
- `ProductKey`
- `CountryKey`
- `DateKey`
- `CustomerKey`
- `InvoiceNo`
- `Quantity`
- `UnitPrice`
- `IsReturn`
- `DebtAdjust`

### Dimension Tables

| Dimension | Description |
|---|---|
| dim_product | Product code and description |
| dim_country | Country information |
| dim_date | Invoice date |
| dim_customers | Customer identification |

The fact table uses foreign keys to connect transactions with their corresponding dimensions.

For transactions without a CustomerID, the pipeline assigns the unknown customer dimension record.

## 7. Data Quality Results

The latest successful pipeline execution produced the following results:

| Metric | Result |
|---|---:|
| Original records | 541,909 |
| Duplicate records removed | 5,268 |
| Transformed records | 536,641 |
| Silver records | 536,641 |
| Gold fact records | 536,641 |
| NULL foreign keys | 0 |
| Incorrect business flags | 0 |

All automated data quality checks passed successfully.

## 8. Pipeline Execution

The complete pipeline is orchestrated through:

`etl_scripts/pipelineGIT.py`

Run the following command from the project root:

```bash
python -m etl_scripts.pipelineGIT
```

The pipeline uses environment variables stored in `.env` for database connection settings.

## 9. Loading Strategy

This project uses a full-refresh loading strategy.

The Silver table is replaced with the latest transformed dataset, and the Gold tables are truncated and repopulated.

Incremental loading and watermark management are not implemented because the project uses a fixed CSV dataset and is designed to rebuild the warehouse from the complete source data.

## 10. Conclusion

This project demonstrates the implementation of a complete ETL workflow using Python, Pandas, SQL and PostgreSQL.

It covers data extraction, transformation, relational database loading, dimensional modeling, SQL-based data warehouse population, logging, and automated data quality validation.