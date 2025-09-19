import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv(r'C:\Users\ahrab\Downloads\archive (2)\housing.csv')

# Group by ocean_proximity and calculate average house value
avg_prices = data.groupby('ocean_proximity')['median_house_value'].mean()

# Create a bar plot
plt.figure(figsize=(10, 6))
avg_prices.plot(kind='bar', color='skyblue')
plt.title('Average House Value by Region (Ocean Proximity)')
plt.xlabel('Location')
plt.ylabel('Average House Value')
plt.xticks(rotation=45)
plt.tight_layout()


plt.savefig('avg_value_by_region.png')
plt.show()