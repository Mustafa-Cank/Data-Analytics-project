import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib as mpl

df=pd.read_csv(r'C:\Users\LENOVO\Desktop\new\cleaned_data.csv')
df['bedroom_per_person']= df['total_bedrooms']/df['population']


fig, ax = plt.subplots(figsize=(8, 6))
plt.hexbin(x='longitude', y='latitude', C='bedroom_per_person', cmap='viridis', norm=None, vmin=0, vmax=15,data=df,gridsize=30)

plt.colorbar(label='Bedrooms per Person')

plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title('Hexbin Plot of Bedrooms per Person')
plt.savefig("bedroom_per_person_hexbin.png")

plt.show()


