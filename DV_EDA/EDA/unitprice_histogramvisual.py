import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

product_data = pd.read_csv(r'C:\Users\hp\Desktop\MBA-Project\Datasets_Transformed\transformed_product_dim.csv')

# Histogram for UnitPrice
plt.figure(figsize=(12, 6))
sns.histplot(product_data['UnitPrice'], bins=40, kde=True)
plt.title('Distribution of UnitPrice')
plt.xlabel('UnitPrice')
plt.ylabel('Frequency')
plt.show()