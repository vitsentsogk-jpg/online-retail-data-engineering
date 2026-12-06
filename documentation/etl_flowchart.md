# ETL Pipeline Flowchart – Online Retail

## Pipeline Overview

The following diagram illustrates the complete ETL workflow, from the original CSV dataset to the Gold analytical layer.

## ETL Architecture

```mermaid
flowchart TD
    A["Source CSV<br/>online_retail.csv"] --> B["EXTRACT<br/>Read CSV with Pandas"]

    B --> C["TRANSFORM<br/>Parse dates and standardize types"]

    C --> D["Data Cleaning<br/>Remove duplicates"]

    D --> E["Business Logic<br/>Identify Returns and Debt Adjustments"]

    E --> F["LOAD SILVER<br/>PostgreSQL"]

    F --> G["Create Gold Tables<br/>Dimensions and Fact"]

    G --> H["GOLD FULL REFRESH"]

    H --> I["Reset Gold Tables<br/>TRUNCATE and RESTART IDENTITY"]

    I --> J["Populate Dimension Tables"]

    J --> K["Populate Fact Table<br/>SQL JOIN operations"]

    K --> L["DATA QUALITY VALIDATION"]

    L --> M{"Validation Passed?"}

    M -->|Yes| N["PIPELINE COMPLETED"]
    M -->|No| O["PIPELINE FAILED<br/>Log Error"]
```

## Pipeline Components

| Stage | Description |
|---|---|
| Extract | Reads the original CSV dataset |
| Transform | Cleans and standardizes the data |
| Load Silver | Loads transformed records into PostgreSQL |
| Create Gold | Creates fact and dimension tables |
| Full Refresh | Clears and repopulates Gold |
| Validation | Executes SQL data quality checks |
| Completion | Reports pipeline success or failure |

## Gold Data Model

The Gold layer follows a dimensional model.

```mermaid
flowchart TD
    P["dim_product"] --> F["fact_retail"]
    C["dim_country"] --> F
    D["dim_date"] --> F
    CU["dim_customers"] --> F
```

The fact table stores transaction-level information and references the four dimension tables through foreign keys.

## Execution

The entire workflow is executed using:

```bash
python -m etl_scripts.pipelineGIT
```

The pipeline automatically performs extraction, transformation, loading, Gold population and data quality validation.