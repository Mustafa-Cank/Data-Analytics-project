import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

df=pd.read_csv('housing.csv')
df['bedroom_per_person']= df['total_bedrooms']/df['population']


fig, ax = plt.subplots(figsize=(8, 6))

plt.hexbin(x='longitude', y='latitude', C='housing_median_age', cmap='viridis',data=df,gridsize=30)

plt.colorbar(label='median age')

plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title('median age')


plt.show()
