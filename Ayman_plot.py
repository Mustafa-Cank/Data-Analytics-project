import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv(r'C:\Users\ahrab\Downloads\archive (2)\housing.csv')

# Create a scatter plot
plt.figure(figsize=(10, 6))
plt.scatter(data['median_income'], data['median_house_value'], alpha=0.5)
plt.title('Income vs House Value in California')
plt.xlabel('Median Income')
plt.ylabel('Median House Value')

# Save the graph as PNG
plt.savefig('income_vs_house_value.png')

# Show the graph (optional)
plt.show()
