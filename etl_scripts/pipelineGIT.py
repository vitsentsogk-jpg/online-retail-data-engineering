
import logging
import os

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

from etl_scripts.extract import extract_sales
from etl_scripts.transform import transform_sales
from etl_scripts.load import load_data


# --------------------------------------------------
# LOGGING CONFIGURATION
# --------------------------------------------------

# How the loggings will activate
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# --------------------------------------------------
# CSV PATH
# --------------------------------------------------

# Find the path to the csv
BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / "data" / "source" / "online_retail.csv"


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

# Load environment variables (.env)
load_dotenv(BASE_DIR / ".env")

# Check required environment variables
required_vars = [
    "DB_USER",
    "DB_PASSWORD",
    "DB_HOST",
    "DB_PORT",
    "DB_NAME"
]

missing_vars = [
    var for var in required_vars
    if not os.getenv(var)
]

if missing_vars:
    raise ValueError(f"Missing environment variables: {missing_vars}")

# Database Connection (PostgreSQL - Localhost)

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(DATABASE_URL)

# --------------------------------------------------
# SQL SCRIPT EXECUTION
# --------------------------------------------------

def execute_sql_file(file_name):

    sql_path = BASE_DIR / "sql_scripts" / file_name

    logging.info(f"Executing SQL script: {file_name}")

    with open(sql_path, "r", encoding="utf-8") as file:
        sql_script = file.read()

    with engine.begin() as connection:
        connection.exec_driver_sql(sql_script)

    logging.info(f"SQL script completed successfully: {file_name}")

# --------------------------------------------------
# GOLD LAYER - FULL REFRESH
# Prevent duplicate records by resetting and reloading Gold tables
# --------------------------------------------------

def execute_gold_pipeline():

    logging.info("Starting Gold Full Refresh...")

    # SQL scripts executed in the correct order
    sql_files = [
        "RESET_GOLD_TABLES.sql",
        "POPULATE_THE_DIMENSION_TABLES.sql",
        "POPULATE_THE_FACT_TABLE.sql"
    ]

    try:
        # Execute all Gold operations in a single transaction
        with engine.begin() as connection:

            for file_name in sql_files:

                sql_path = BASE_DIR / "sql_scripts" / file_name

                logging.info(f"Executing: {file_name}")

                with open(sql_path, "r", encoding="utf-8") as file:
                    sql_script = file.read()

                connection.exec_driver_sql(sql_script)

        logging.info("Gold Full Refresh completed successfully.")

    except Exception:
        logging.exception("Gold Full Refresh failed. Transaction rolled back.")
        raise

# --------------------------------------------------
# DATA VALIDATION
# --------------------------------------------------

def validate_data():

    logging.info("Starting data validation...")

    with engine.connect() as conn:

        result = conn.exec_driver_sql(
            (BASE_DIR / "sql_scripts" / "VALIDATION_QUERIES.sql").read_text(
                encoding="utf-8"
            )
        ).mappings().one()

    if result["silver_rows"] != result["gold_rows"]:
        raise ValueError("Silver and Gold row counts do not match!")

    if result["null_foreign_keys"] != 0:
        raise ValueError("NULL Foreign Keys found!")

    if result["incorrect_records"] != 0:
        raise ValueError("Incorrect business flags found!")

    logging.info("All Data Quality Checks PASSED!")

# --------------------------------------------------
# MAIN PIPELINE
# --------------------------------------------------

def run_pipeline():

    logging.info("========== PIPELINE STARTED ==========")

    try:
        # CREATE SCHEMAS
        execute_sql_file("CREATE_SILVER_GOLD_SCHEMAS.sql")

        # EXTRACT
        df = extract_sales(CSV_PATH)

        # TRANSFORM
        df_t = transform_sales(df)

        # LOAD
        load_data(df_t, engine)

        # GOLD LAYER
        logging.info("========== GOLD LAYER STARTED ==========")

        # CREATE GOLD TABLES
        execute_sql_file("CREATE_DIMENSION_TABLES.sql")
        execute_sql_file("CREATE_FACT_TABLE.sql")

        # GOLD FULL REFRESH
        execute_gold_pipeline()

        logging.info("========== GOLD LAYER COMPLETED SUCCESSFULLY ==========")

        logging.info("========== VALIDATION STARTED ==========")

        # DATA VALIDATION  
        validate_data()

        logging.info("========== VALIDATION COMPLETED SUCCESSFULLY ==========")

        logging.info("========== PIPELINE COMPLETED SUCCESSFULLY ==========")

    except Exception:

        logging.exception("PIPELINE FAILED")
        raise


if __name__ == "__main__":
    run_pipeline()
