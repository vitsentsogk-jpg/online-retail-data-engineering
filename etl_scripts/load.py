import logging
from sqlalchemy import text

def load_data(df, engine):

    logging.info("Starting data loading...")

    try:
        #Load Data into PostrgreSQL
        df.to_sql(
            #table name
            name="online_retail",
            #connection to engine
            con=engine,
            #schema name
            schema="online_retail_silver",
            if_exists="replace",
            index=False
        )

        logging.info("Data loaded successfully!")
        logging.info(f"Rows loaded: {len(df)}")

    except Exception as e:
        logging.error(f"Loading failed: {e}")
        raise