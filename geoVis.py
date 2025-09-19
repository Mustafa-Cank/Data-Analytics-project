import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import geopandas as gpd


# Load the dataset
df = pd.read_csv("housing.csv")


# Sort the dataset by median house value
df_sorted = df.sort_values(by="median_house_value", ascending=True)

# Create GeoDataFrame
gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.longitude, df.latitude))

#geographical distribution of median house values
plt.figure(figsize=(10, 10))
gdf.plot(column='median_house_value', cmap='viridis', legend=True, markersize=5)
plt.title('Geographical Distribution of Median House Values in California')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()


#median house value distribution
plt.figure(figsize=(10, 6))
sns.histplot(df['median_house_value'], bins=30, kde=True)
plt.title('Distribution of Median House Value')
plt.xlabel('Median House Value')
plt.ylabel('Frequency')
plt.show()