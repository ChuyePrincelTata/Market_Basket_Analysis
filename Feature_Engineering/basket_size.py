import pandas as pd

# Load the transaction data from a CSV file
transactions = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_transaction_item_fact.csv')

# Calculate Total Basket Size (total quantity of items per transaction)
total_basket_size = transactions.groupby('TransactionID')['Quantity'].sum().reset_index()
total_basket_size.columns = ['TransactionID', 'Total_Basket_Size']

# Calculate Distinct Basket Size (number of different products per transaction)
distinct_basket_size = transactions.groupby('TransactionID')['ProductID'].nunique().reset_index()
distinct_basket_size.columns = ['TransactionID', 'Distinct_Basket_Size']

# Merge both results into a single DataFrame
basket_sizes = pd.merge(total_basket_size, distinct_basket_size, on='TransactionID')

# Save the results to a new CSV file
basket_sizes.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Feature_Engineering\Dataset_Feature_Engineering\basket_size.csv', index=False)

# Display the resulting DataFrame
print(basket_sizes)