import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the data from the csv file into memory
df = pd.read_csv("housing.csv")

# Create bins for the median income vals
num_bins = 20
income_bins = np.linspace(df["median_income"].min(), df["median_income"].max(), num_bins)

# Group the data into said bins and get the average house val for each group
grouped = df.groupby(pd.cut(df["median_income"], income_bins))["median_house_value"].mean()

# Calculate the middle value of each bin for the x-axis
average_bin_val = 0.5 * (income_bins[:-1] + income_bins[1:])

# Plot the results on matplot
plt.figure(figsize=(10, 6))
plt.plot(average_bin_val, grouped, marker='o', linestyle='-')  # Plot line with markers

# Add tiitle and labels to the chart
plt.title("Average House Value vs. Median Income (in tens of thousands)")
plt.xlabel("Median Income (tens of thousands)")
plt.ylabel("Average House Value")
plt.grid(True)
plt.show()
