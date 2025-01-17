import pandas as pd
import numpy as np

# Load the product dataset
product_data = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_product_dim.csv')

# Calculate summary statistics for UnitPrice
unit_price_mean = np.mean(product_data['UnitPrice'])
unit_price_median = np.median(product_data['UnitPrice'])
unit_price_range = np.max(product_data['UnitPrice']) - np.min(product_data['UnitPrice'])
unit_price_std = np.std(product_data['UnitPrice'])

# Create a DataFrame for UnitPrice statistics
unit_price_stats = pd.DataFrame({
    'Statistic': ['Mean', 'Median', 'Range', 'Standard Deviation'],
    'Value': [unit_price_mean, unit_price_median, unit_price_range, unit_price_std]
})

print("Unit Price Statistics:")
print(unit_price_stats)