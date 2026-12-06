import pandas as pd
import logging

def transform_sales(df):

    logging.info("Starting data transformation...")

    try:
        #Keep the original extracted DataFrame unchanged
        df_t = df.copy()
    
        #Remove duplicate rows
        initial_rows = len(df_t)
    
        df_t = df_t.drop_duplicates()
    
        removed_rows = initial_rows - len(df_t)
    
        logging.info(f"Duplicates removed:{removed_rows}")
    
        # Convert InvoiceDate to datetime
        # errors="coerce" is to avoid error if the data format doesnt match
    
        df_t["InvoiceDate"] = pd.to_datetime(df_t["InvoiceDate"],errors="coerce")
    
        # Convert CustomerID to nullable integer
        df_t["CustomerID"] = df_t["CustomerID"].astype("Int64")
    
    
        #flag on returns so we can easily search
        df_t["Returns"] = df_t["Quantity"] < 0
    
        #flag on DebtAdjust so we can easily search
        df_t['DebtAdjust'] = df_t['UnitPrice'] < 0
    
        logging.info("Transformation completed successfully.")
        logging.info(f"Rows after transformation: {len(df_t)}")
    
        return df_t
    except Exception as e:
        logging.error(f"Transformation failed: {e}")
        raise
