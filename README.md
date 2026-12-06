# Online Retail Data Engineering Pipeline

## Project Overview

This project implements an end-to-end ETL pipeline using the Online Retail dataset.

The pipeline extracts raw retail transaction data from a CSV file, transforms and cleans the data using Python and Pandas, loads the processed data into PostgreSQL, and organizes it into a dimensional model consisting of fact and dimension tables.

The project follows a Bronze/Silver/Gold-style data architecture and uses a full-refresh strategy to rebuild the Gold layer whenever the pipeline runs.

## Architecture

The pipeline consists of three main layers:

- **Source:** Original Online Retail CSV dataset.
- **Silver:** Cleaned and transformed transaction data stored in PostgreSQL.
- **Gold:** Analytical data model containing a fact table and dimension tables.

### ETL Workflow

1. **Extract:** Read the raw CSV dataset.
2. **Transform:** Parse dates, standardize data types, identify returns and debt adjustments, and remove duplicate records.
3. **Load Silver:** Load the transformed dataset into PostgreSQL.
4. **Create Gold tables:** Create the fact and dimension tables if they do not already exist.
5. **Gold Full Refresh:** Reset and repopulate the Gold tables.
6. **Data Validation:** Execute SQL-based data quality checks.
7. **Pipeline Completion:** Report success or failure through application logs.

## Technologies Used

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Psycopg2
- Python-dotenv
- SQL

## Prerequisites

Before running this project, make sure you have:

- Python installed.
- PostgreSQL Server installed and running, either locally or on a remote host.
- A PostgreSQL database available for the pipeline.
- The required database credentials.

**Note:** A graphical database client such as DBeaver or pgAdmin is optional. The pipeline connects directly to PostgreSQL using SQLAlchemy and Psycopg2.

## Dataset

**Online Retail Dataset**

Source: [Kaggle – Online Retail Dataset](https://www.kaggle.com/datasets/ulrikthygepedersen/online-retail-dataset)

The original dataset contains 541,909 transaction records and 8 columns.

The dataset file is not included in this repository. Download it from Kaggle and place it in:

`data/source/online_retail.csv`

## Data Transformation

The transformation process includes:

- Converting `InvoiceDate` into a datetime format.
- Converting `CustomerID` into a nullable integer type.
- Removing duplicate records.
- Identifying returned transactions using negative quantities.
- Identifying debt adjustments using negative unit prices.

After removing duplicates, the transformed dataset contains **536,641 records**.

## Data Warehouse Design

The Gold layer uses a dimensional model.

### Fact Table

`online_retail_gold.fact_retail`

Stores transaction-level information, including:

- Invoice number
- Product key
- Country key
- Date key
- Customer key
- Quantity
- Unit price
- Return indicator
- Debt adjustment indicator

### Dimension Tables

| Table | Description |
|---|---|
| `dim_product` | Product information |
| `dim_country` | Country information |
| `dim_date` | Transaction date information |
| `dim_customers` | Customer information |

Foreign keys connect the fact table to the dimension tables.

## Data Quality Validation

The pipeline automatically executes SQL validation checks after the Gold layer has been populated.

The checks verify that:

1. Silver and Gold contain the same number of records.
2. No foreign key columns contain NULL values.
3. Return and debt adjustment flags are consistent with the underlying transaction values.

If a validation check fails, the pipeline raises an error and reports the failure in the logs.

## Project Structure

```text
data_engineering_project/
│
├── data/
│   └── source/
│       └── online_retail.csv
│
├── etl_scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipelineGIT.py
│
├── sql_scripts/
│   ├── CREATE_SILVER_GOLD_SCHEMAS.sql
│   ├── CREATE_DIMENSION_TABLES.sql
│   ├── CREATE_FACT_TABLE.sql
│   ├── RESET_GOLD_TABLES.sql
│   ├── POPULATE_THE_DIMENSION_TABLES.sql
│   ├── POPULATE_THE_FACT_TABLE.sql
│   └── VALIDATION_QUERIES.sql
│
├── documentation/
│   ├── project_design.md
│   └── etl_flowchart.md
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd data_engineering_project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a `.env` file in the project root directory:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
```

Replace `your_password` with your PostgreSQL password.

### 5. Add the dataset

Download the Online Retail CSV file from Kaggle and place it in:

```text
data/source/online_retail.csv
```

## Run the Pipeline

Execute the following command from the project root directory:

```bash
python -m etl_scripts.pipelineGIT
```

The command executes the complete ETL workflow, from extraction to Gold layer population and data quality validation.

## Execution Results

The latest successful execution produced the following results:

| Metric | Result |
|---|---:|
| Original records | 541,909 |
| Duplicate records removed | 5,268 |
| Transformed records | 536,641 |
| Silver records | 536,641 |
| Gold fact records | 536,641 |
| Data quality checks | PASSED |

All automated data quality checks passed successfully.

## Documentation

Additional project documentation is available in the `documentation/` directory:

- `project_design.md` – Project design and architecture.
- `etl_flowchart.md` – ETL workflow description.

## Future Improvements

Possible extensions include:

- Adding automated unit tests.
- Implementing additional data quality checks.
- Containerizing the pipeline with Docker.
- Scheduling automated pipeline execution.

---

**Project:** Online Retail Data Engineering Pipeline  
**Purpose:** End-to-end ETL and dimensional data warehouse implementation.