import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from geopy.distance import geodesic
import numpy as np

# Load dataset
df = pd.read_csv('housing.csv')

# Set multiple coastal points along California coast in array
coastal_points = [
    (32.7157, -117.1611),  # San Diego
    (34.0194, -118.4912),  # Santa Monica
    (36.6002, -121.8947),  # Monterey
    (37.7749, -122.4194),  # San Francisco
    (38.4405, -123.8140),  # Mendocino
    (40.8021, -124.1637),  # Eureka
]

# Calculate minimum distance to the coast for each row
def min_distance_to_coast(lat, lon):
    return min(geodesic((lat, lon), coastal_point).km for coastal_point in coastal_points)

    #geodesic function calculates distance between two points,
    #using the lat and long values for each housing point, compare it to the coastal points
    #iterates process for each coastal point in array, and returns the minimum distance,
    #which is the distance from the house to the coast roughly



df['ocean_proximity_km'] = df.apply(lambda row: min_distance_to_coast(row['latitude'], row['longitude']), axis=1)

#Creates an ocean proximity (km) column in the dataset, by applying the min_distance_to_coast function
#to each row in the table, each row stores attributes for a single house and so uses the long and lat
#values to get the ocean proximity in kilometres for every house in the dataset

#Each row in this new column represents the minimum distance from the house to the nearest coastal city and hence a rough ocean proximity.

# Categorize distances into proximity bands to create individual graphs from
def categorize_proximity(distance):
    if distance <= 5:
        return 'Very Close'
    elif distance <= 20:
        return 'Close'
    elif distance <= 50:
        return 'Moderate'
    elif distance <= 100:
        return 'Far'
    else:
        return 'Inland'

df['ocean_proximity_band'] = df['ocean_proximity_km'].apply(categorize_proximity)

#Each house is assigned to a band by applying the categorise function to each value in the ocean km prox colum


# Create multiple plots for each band with colour heatmap to represent house value
bands = ['Very Close', 'Close', 'Moderate', 'Far', 'Inland']
plt.figure(figsize=(15, 10))
plt.suptitle('Ocean Proximity to Price', fontsize=16) 

for i, band in enumerate(bands, 1): # iterates through each prox band, enumerate function used because it gives each band a number starting at 1
    plt.subplot(2, 3, i)           #subplot with 2 rows 3 columns, i is the next grid plot
    scatter = sns.scatterplot(
        data=df[df['ocean_proximity_band'] == band], #takes data only from current band
        x='ocean_proximity_km',
        y='median_house_value',
        hue='median_house_value', #heatmap colours each point using its median house price value
        palette='viridis',  # Colour 'viridis' for clear mid-range contrast
        alpha=0.7 #make point 70% opacity so that overlayed points are still visible
    )
    scatter.legend_.remove()   
    plt.title(f'{band} to Ocean') #unique band title for each plot
    plt.xlabel('Distance To Coast (km)')
    plt.ylabel('House Value')

plt.colorbar(scatter.collections[0], label='House Value', orientation='vertical', ax=plt.gca()) #adds heatmap colour legend
plt.tight_layout(rect=[0, 0.03, 1, 0.95])  # Prevent layout overlap
plt.show() 

# Plot histogram of ocean proximity distances
plt.figure(figsize=(10, 6))
sns.histplot(df['ocean_proximity_km'], bins=50, kde=True, color='royalblue') #50 unit intervals
plt.title('Distribution of Ocean Proximity Distances', fontsize=16)
plt.xlabel('Distance To Coast (km)', fontsize=12)
plt.ylabel('Number of Houses', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.5) #dotted gridlines 50% opacity for readability
plt.show()
