import pandas as pd
import logging


def extract_sales(csv_path):

    logging.info("Starting data extraction...")

    try:
        df = pd.read_csv(csv_path)

        logging.info("Data extracted successfully.")
        logging.info(f"Rows extracted: {len(df)}")
        logging.info(f"Columns extracted: {len(df.columns)}")

        return df

    except FileNotFoundError:
        logging.error(f"File not found: {csv_path}")
        raise

    except Exception as e:
        logging.error(f"Extraction failed: {e}")
        raise
