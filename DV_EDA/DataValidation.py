import pandas as pd
from sqlalchemy import create_engine, text

# Create a database connection
engine = create_engine('mysql+pymysql://root:@localhost/db_market_basket_analysis')

def validate_data():
    # Load data from CSV
    customer_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_customer_dim.csv')
    product_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_product_dim.csv')
    time_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_time_dim.csv')
    transaction_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_transaction_fact.csv')
    transaction_item_df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_transaction_item_fact.csv')

    # 1. Row Count Verification
    with engine.connect() as connection:
        # Verification count for customer_dim
        customer_db_count = connection.execute(text("SELECT COUNT(*) FROM customer_dim")).scalar()
        customer_csv_count = len(customer_df)
        print(f"customer_dim: CSV Count = {customer_csv_count}, DB Count = {customer_db_count}")
        assert customer_csv_count == customer_db_count, f"Row count mismatch for customer_dim: CSV has {customer_csv_count}, DB has {customer_db_count}"
        print("Row count verification successful for customer_dim!\n")
        
    # Verification count for product_dim
        product_db_count = connection.execute(text("SELECT COUNT(*) FROM product_dim")).scalar()
        product_csv_count = len(product_df)
        print(f"product_dim: CSV Count = {product_csv_count}, DB Count = {product_db_count}")
        assert product_csv_count == product_db_count, f"Row count mismatch for product_dim: CSV has {product_csv_count}, DB has {product_db_count}"
        print("Row count verification successful for product_dim!\n")

    # Verification count for time_dim
        time_db_count = connection.execute(text("SELECT COUNT(*) FROM time_dim")).scalar()
        time_csv_count = len(time_df)
        print(f"time_dim: CSV Count = {time_csv_count}, DB Count = {time_db_count}")
        assert time_csv_count == time_db_count, f"Row count mismatch for time_dim: CSV has {time_csv_count}, DB has {time_db_count}"
        print("Row count verification successful for time_dim!\n")

    # Verification count for transaction_fact
        transaction_db_count = connection.execute(text("SELECT COUNT(*) FROM transaction_fact")).scalar()
        transaction_csv_count = len(transaction_df)
        print(f"transaction_fact: CSV Count = {transaction_csv_count}, DB Count = {transaction_db_count}")
        assert transaction_csv_count == transaction_db_count, f"Row count mismatch for transaction_fact: CSV has {transaction_csv_count}, DB has {transaction_db_count}"
        print("Row count verification successful for transaction_fact!\n")

    # Verification count for transaction_item_fact
        transaction_item_db_count = connection.execute(text("SELECT COUNT(*) FROM transaction_item_fact")).scalar()
        transaction_item_csv_count = len(transaction_item_df)
        print(f"transaction_item_fact: CSV Count = {transaction_item_csv_count}, DB Count = {transaction_item_db_count}")
        assert transaction_item_csv_count == transaction_item_db_count, f"Row count mismatch for transaction_item_fact: CSV has {transaction_item_csv_count}, DB has {transaction_item_db_count}"
        print("Row count verification successful for transaction_item_fact!\n")

validate_data()