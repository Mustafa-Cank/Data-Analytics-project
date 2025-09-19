import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point
import contextily as ctx
import numpy as np

# Displaying californa boundary lines on the graph

# Load US states boundaries from an online GeoJSON file
url = "https://eric.clst.org/assets/wiki/uploads/Stuff/gz_2010_us_040_00_500k.json"
states = gpd.read_file(url)

# Filter the GeoDataFrame to just California
california = states[states['NAME'] == 'California']

# Load the csv file into a pandas datafram so we can better manipulate data
df = pd.read_csv("housing.csv")

#created list of point objects from the lat and long columis in the dataframe
geometry = [Point(xy) for xy in zip(df['longitude'], df['latitude'])]

#create geopandas df from our pandas df with lat and long values (geomerty) and set co-ord ref to WGS84 (EPSG:4326)
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

# convert geodata to to web mercator(standard for most online maps) to ensure all the values line up correctly
#with the cali basemap
gdf = gdf.to_crs(epsg=3857)
california = california.to_crs(epsg=3857)

# create bins for similar data so we can also differentiate based on price and give diff colors
# set number of bins
num_bins = 5
bins = np.linspace(gdf["median_house_value"].min(), gdf["median_house_value"].max(), num_bins + 1)
# display labesl for the bins and also round the dta so iy lines up better
labels = [f"${int(bins[i]):,} - ${int(bins[i+1]):,}" for i in range(num_bins)]
# Assign each property to a bin
gdf["price_bin"] = pd.cut(gdf["median_house_value"], bins=bins, labels=labels, include_lowest=True)

# set colors for bins
colors = ['red', 'blue', 'green', 'purple', 'orange']

#make dict and map each bin label to a label color
color_dict = {label: colors[i] for i, label in enumerate(labels)}

#plot data on matplot
fig, ax = plt.subplots(figsize=(10, 10))

# plot california boundaries
california.boundary.plot(ax=ax, edgecolor='black', linewidth=1)

# Plot each price bin with its relevnt color.
#map through col dict and assign colors
for label, color in color_dict.items():
    group = gdf[gdf["price_bin"] == label]
    group.plot(ax=ax, marker='o', color=color, markersize=5, label=label, alpha=0.7)

# Add a background map from CartoDB so you can see your points on an actual map.
ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron)

# display plot + titles
plt.legend(title="Median House Value Ranges")
plt.title("California Housing Data by House Price Range")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()
