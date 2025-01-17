import pandas as pd

# Load the Time_dim dataset from a CSV file
df = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_time_dim.csv')

# Ensure 'Date' is treated as a string to extract month
df['Date'] = pd.to_datetime(df['Date']).dt.date  # Convert to date only if necessary

# Create feature table for weekends (Saturday and Sunday)
weekend_ids = df[df['WeekDay'].isin(['Saturday', 'Sunday'])][['TimeID', 'Date']]
weekend_feature_table = weekend_ids.copy()

# Create feature table for working days (Monday to Friday)
working_days_ids = df[df['WeekDay'].isin(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])][['TimeID', 'Date']]
working_days_feature_table = working_days_ids.copy()

# Create feature table for holidays (dates in June, July, August)
holiday_ids = df[df['Date'].apply(lambda x: x.month in [6, 7, 8])][['TimeID', 'Date']].copy()

# Save feature tables to CSV files
weekend_feature_table.to_csv(r'C:\Users\hp\Desktop\MBA-Project\DV_EDA\Dataset_Feature_Engineering\weekend_feature_table.csv', index=False)
working_days_feature_table.to_csv(r'C:\Users\hp\Desktop\MBA-Project\DV_EDA\Dataset_Feature_Engineering\working_days_feature_table.csv', index=False)
holiday_ids.to_csv(r'C:\Users\hp\Desktop\MBA-Project\DV_EDA\Dataset_Feature_Engineering\holiday_feature_table.csv', index=False)

# Output the feature tables
print("Weekend Feature Table:")
print(weekend_feature_table)

print("\nWorking Days Feature Table:")
print(working_days_feature_table)

print("\nHoliday Feature Table:")
print(holiday_ids)