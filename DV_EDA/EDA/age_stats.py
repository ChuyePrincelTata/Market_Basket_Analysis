import pandas as pd
import numpy as np

# Load the customer dataset
customer_data = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_customer_dim.csv')

# Calculate summary statistics for Age
age_mean = np.mean(customer_data['Age'])
age_median = np.median(customer_data['Age'])
age_min = np.min(customer_data['Age'])
age_max = np.max(customer_data['Age'])
age_range = age_max - age_min
age_std = np.std(customer_data['Age'])

# Create a DataFrame for Age statistics
age_stats = pd.DataFrame({
    'Statistic': ['Mean', 'Median', 'Min Age', 'Max Age', 'Range', 'Standard Deviation'],
    'Value': [age_mean, age_median, age_min, age_max, age_range, age_std]
})

print("\nAge Statistics:")
print(age_stats)