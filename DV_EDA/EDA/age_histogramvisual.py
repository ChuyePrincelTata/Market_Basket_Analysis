import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

customer_data = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_customer_dim.csv')

# Histogram for Age
plt.figure(figsize=(12, 6))
sns.histplot(customer_data['Age'], bins=50, kde=True)
plt.title('Distribution of Age')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()