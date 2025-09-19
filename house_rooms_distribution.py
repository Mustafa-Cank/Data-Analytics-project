
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#mustafa
# Load the dataset
df = pd.read_csv('housing.csv')

# Set the style of seaborn
sns.set(style='whitegrid')

# Scatter plot of total rooms vs median house value
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='total_rooms', y='median_house_value', alpha=0.6)
plt.title('Relationship Between Total Rooms and Median House Value')
plt.xlabel('Total Rooms')
plt.ylabel('Median House Value')
plt.show()


# Geographical distribution of house prices
#NOT INCLUDED IN FINAL PROGRAM AS SIMILAR VISUALISATION DONE IN geoVis.py
#plt.figure(figsize=(10, 6))
#sns.scatterplot(data=df, x='longitude', y='latitude', hue='median_house_value', palette='cool', alpha=0.7)
##plt.title('Geographical Distribution of House Prices')
#plt.xlabel('Longitude')
#plt.ylabel('Latitude')
#plt.show()
