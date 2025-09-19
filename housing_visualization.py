import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#ayman
# Load the dataset
data = pd.read_csv("housing.csv")

# Set the style of seaborn
sns.set(style='whitegrid')

# Create a scatter plot
plt.figure(figsize=(10, 6))
sns.scatterplot(data=data, x='total_rooms', y='median_house_value', alpha=0.6)

# Add titles and labels
plt.title('Relationship Between Total Rooms and Median House Value', fontsize=16)
plt.xlabel('Total Rooms', fontsize=14)
plt.ylabel('Median House Value', fontsize=14)

# Show the plot
plt.show()
