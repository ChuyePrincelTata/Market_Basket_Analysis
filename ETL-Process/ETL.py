import pandas as pd
from sqlalchemy import create_engine

# Step 1: Establish Database Connection using SQLAlchemy
def create_connection():
    try:
        engine = create_engine('mysql+pymysql://root:@localhost/db_market_basket_analysis')
        print("Connected to MySQL database")
        return engine
    except Exception as err:
        print(f"Error: {err}")
        return None

# Step 2: Extract Data
def extract_data():
    customer_df = product_df = time_df = transaction_df = transaction_item_df = pd.DataFrame()

    try:
        customer_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets\customer_dim.csv')
    except FileNotFoundError as e:
        print(f"Customer file not found: {e}")

    try:
        product_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets\product_dim.csv')
    except FileNotFoundError as e:
        print(f"Product file not found: {e}")

    try:
        time_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets\time_dim.csv')
    except FileNotFoundError as e:
        print(f"Time file not found: {e}")

    try:
        transaction_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets\transaction_fact.csv')
    except FileNotFoundError as e:
        print(f"Transaction file not found: {e}")

    try:
        transaction_item_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets\transaction_item_fact.csv')
    except FileNotFoundError as e:
        print(f"Transaction Item file not found: {e}")

    print("Data extraction completed.")
    return customer_df, product_df, time_df, transaction_df, transaction_item_df

# Step 3: Transform Data
def transform_data(customer_df, product_df, time_df, transaction_df, transaction_item_df):
    # Data Cleaning
    # Removing duplicates
    customer_df.drop_duplicates(inplace=True)
    product_df.drop_duplicates(inplace=True)
    time_df.drop_duplicates(inplace=True)
    transaction_df.drop_duplicates(inplace=True)
    transaction_item_df.drop_duplicates(inplace=True)

    # Filling blanks in the datawarehouse
    customer_df.ffill(inplace=True)
    product_df.ffill(inplace=True)
    time_df.ffill(inplace=True)
    transaction_df.fillna(0, inplace=True)
    transaction_item_df.fillna(0, inplace=True)

    # Adjust the primary key for transaction_item_fact to follow an auto-increment format
    transaction_item_df.reset_index(drop=True, inplace=True)  # Reset index
    transaction_item_df['Transaction_ItemID'] = range(1, len(transaction_item_df) + 1)  # Auto-increment primary key

    # Changing the date format to suite the MySQL Date Datatype 
    if 'Date' in time_df.columns:
        time_df['Date'] = pd.to_datetime(time_df['Date'], format='%d/%m/%Y').dt.strftime('%Y-%m-%d')

    # Adjusting records and maintaining data consistency
    # Step to retrieve prices from product_dim and calculate Amount
    merged_df = transaction_item_df.merge(product_df[['ProductID', 'UnitPrice']], on='ProductID', how='left', suffixes=('', '_product'))
    
    # Calculate Amount in transaction_item_fact
    transaction_item_df['Amount'] = merged_df['UnitPrice'] * transaction_item_df['Quantity']

    # Calculate Total Amount for Each Transaction
    transaction_totals = transaction_item_df.groupby('TransactionID')['Amount'].sum().reset_index()
    transaction_totals.rename(columns={'Amount': 'total_amount'}, inplace=True)

    # Update TotalAmount in transaction_fact
    transaction_df = transaction_df.merge(transaction_totals, on='TransactionID', how='left')
    transaction_df['TotalAmount'] = transaction_df['total_amount'].fillna(0)  # Fill NaN with 0 if no transactions

    # Droping the 'total_amount' column (Doesn't match the database schema)
    transaction_df.drop(columns=['total_amount'], inplace=True, errors='ignore')    

    # Save transformed data
    customer_df.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_customer_dim.csv', index=False)
    product_df.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_product_dim.csv', index=False)
    time_df.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_time_dim.csv', index=False)
    transaction_df.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_transaction_fact.csv', index=False)
    transaction_item_df.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_transaction_item_fact.csv', index=False)
    print("The files containing the transformed data created and stored succesfully.")

    print("Data transformation completed for all tables.")
    return customer_df, product_df, time_df, transaction_df, transaction_item_df

# Step 4: Load Data into Database
def load_data(engine, customer_df, product_df, time_df, transaction_df, transaction_item_df):
    try:
        with engine.connect() as connection:
            # Load customer data
            customer_df.to_sql('customer_dim', con=connection, if_exists='append', index=False)
            print("Customer data loaded into datawarehouse successfully.")

            # Load product data
            product_df.to_sql('product_dim', con=connection, if_exists='append', index=False)
            print("Product data loaded into datawarehouse successfully.")

            # Load time data
            time_df.to_sql('time_dim', con=connection, if_exists='append', index=False)
            print("Time data loaded into datawarehouse successfully.")

            # Load transaction data
            transaction_df.to_sql('transaction_fact', con=connection, if_exists='append', index=False)
            print("Transaction data loaded into datawarehouse successfully.")

            # Load transaction item data
            transaction_item_df.to_sql('transaction_item_fact', con=connection, if_exists='append', index=False)
            print("Transaction item data loaded into datawarehouse successfully.")

    except Exception as e:
        print(f"Error during data loading: {e}")

# Main ETL Process
def main():
    engine = create_connection()
    if engine is None:
        return

    customer_df, product_df, time_df, transaction_df, transaction_item_df = extract_data()
    
    # Check if any DataFrame is empty
    if (customer_df.empty and product_df.empty and time_df.empty and transaction_df.empty and transaction_item_df.empty):
        print("No data loaded. ETL process cannot continue.")
        return

    transformed_dfs = transform_data(customer_df, product_df, time_df, transaction_df, transaction_item_df)
    load_data(engine, *transformed_dfs)

    print("ETL process completed successfully.")

if __name__ == "__main__":
    main()