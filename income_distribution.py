import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#mustafa
# Load the dataset
df = pd.read_csv('housing.csv')

# Set the style of seaborn
sns.set(style='whitegrid')

# Income distribution histogram
plt.figure(figsize=(10, 6))
sns.histplot(df['median_income'], bins=30, kde=True)
plt.title('Income Distribution')
plt.xlabel('Median Income')
plt.ylabel('Frequency')
plt.show()