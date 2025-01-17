import pandas as pd

# Load the transaction data from a CSV file
transactions = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_transaction_item_fact.csv')
products = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_product_dim.csv')

# Calculate item frequency
item_frequency = transactions.groupby('ProductID')['Quantity'].sum().reset_index()
item_frequency.columns = ['ProductID', 'Frequency']

# Merge item frequency with product names
item_frequency_with_names= pd.merge(item_frequency, products[['ProductID', 'ProductName']], on='ProductID')

# Save the results to a new CSV file
output_file_path = 'item_frequency_with_names_output.csv'  # Specify the output file path
item_frequency_with_names.to_csv(r'C:\Users\hp\Desktop\MBA-Project\Feature_Engineering\Dataset_Feature_Engineering\item_frequency_table.csv', index=False)

# Display the resulting DataFrame
print(item_frequency_with_names)