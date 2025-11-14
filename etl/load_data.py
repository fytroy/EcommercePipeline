import pandas as pd
import glob
import os
from sqlalchemy import create_engine
import time

def main():
    print("ETL process started...")

    # -----------------------------------------------------------------
    # STEP 1: SET UP DATABASE CONNECTION
    # -----------------------------------------------------------------
    # This is the connection string for SQL Server using Windows Authentication.
    # Update 'YOUR_SERVER_NAME' to your actual SQL Server instance name.
    # (e.g., 'DESKTOP-12345\SQLEXPRESS' or 'localhost')

    # --- !! EDIT THIS LINE !! ---
    server_name = "localhost\SQLEXPRESS"  # <-- !! REPLACE THIS !!
    database_name = "olist_db"

    # Using Windows Authentication (Trusted_Connection=yes)
    connection_string = f"mssql+pyodbc://@{server_name}/{database_name}?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes"

    try:
        engine = create_engine(connection_string)
        # Test the connection
        with engine.connect() as conn:
            print(f"Successfully connected to database '{database_name}' on server '{server_name}'.")
    except Exception as e:
        print("Error: Could not connect to the database.")
        print(f"Connection String: {connection_string}")
        print(f"Error details: {e}")
        return  # Exit if connection fails

    # -----------------------------------------------------------------
    # STEP 2: EXTRACT (Read CSV files)
    # -----------------------------------------------------------------
    data_path = "data"  # Assuming 'data' folder is in the same directory
    all_files = glob.glob(os.path.join(data_path, "*.csv"))

    if not all_files:
        print(f"Error: No CSV files found in the '{data_path}' directory.")
        print("Please make sure you unzipped the data into a 'data' folder.")
        return

    dataframes = {}
    print(f"Found {len(all_files)} CSV files. Loading...")

    for file in all_files:
        # Get table name from file name (e.g., 'olist_orders_dataset.csv' -> 'orders')
        file_name = os.path.basename(file)
        table_name = file_name.replace("olist_", "").replace("_dataset.csv", "").replace(".csv", "")

        dataframes[table_name] = pd.read_csv(file)
        print(f"  - Loaded '{file_name}' into '{table_name}' dataframe.")

    # -----------------------------------------------------------------
    # STEP 3: TRANSFORM (Clean and Prepare Data)
    # -----------------------------------------------------------------
    print("Transforming data (cleaning, converting data types)...")

    # We need to convert several columns to datetime objects.
    # Errors='coerce' will turn any bad date formats into 'NaT' (Not a Time), which SQL can handle as NULL.

    if 'orders' in dataframes:
        date_cols = ['order_purchase_timestamp', 'order_approved_at',
                     'order_delivered_carrier_date', 'order_delivered_customer_date',
                     'order_estimated_delivery_date']
        for col in date_cols:
            dataframes['orders'][col] = pd.to_datetime(dataframes['orders'][col], errors='coerce')
        print("  - Transformed 'orders' date columns.")

    if 'order_reviews' in dataframes:
        date_cols = ['review_creation_date', 'review_answer_timestamp']
        for col in date_cols:
            dataframes['order_reviews'][col] = pd.to_datetime(dataframes['order_reviews'][col], errors='coerce')
        print("  - Transformed 'order_reviews' date columns.")

    # --- Merge Example (Optional but good practice) ---
    # While we're loading raw tables, you could also create merged tables here.
    # For now, we'll keep them separate to model in SQL, which is a common pro-level workflow.

    # -----------------------------------------------------------------
    # STEP 4: LOAD (Write to SQL Server)
    # -----------------------------------------------------------------
    print(f"Loading {len(dataframes)} tables into SQL Server...")
    start_time = time.time()

    for table_name, df in dataframes.items():
        print(f"  - Writing '{table_name}' to database...")
        try:
            # Write dataframe to a new table in SQL Server
            # 'if_exists='replace'' will drop the table first if it already exists.
            # This is good for development, so we can re-run the script.
            df.to_sql(table_name, engine, if_exists='replace', index=False, chunksize=1000)
            print(f"    ...Done.")
        except Exception as e:
            print(f"    ...Error writing table '{table_name}': {e}")

    end_time = time.time()
    print(f"All tables loaded successfully in {end_time - start_time:.2f} seconds.")
    print("ETL process completed.")

if __name__ == "__main__":
    main()