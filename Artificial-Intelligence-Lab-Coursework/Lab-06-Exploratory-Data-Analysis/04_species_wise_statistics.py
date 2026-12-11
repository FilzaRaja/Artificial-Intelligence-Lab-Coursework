
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Define column names
columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

# Load the dataset from the URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
data = pd.read_csv(url, names=columns)

# Compute group statistics
species_stats = data.groupby('species')['petal_width'].agg(['mean', 'median'])
print("Petal Width Statistics by Species:")
print(species_stats)

# Identify species with highest average petal width
max_species = species_stats['mean'].idxmax()
print(f"Species with highest average petal width: {max_species}")

# Visualization
plt.figure(figsize=(12, 5))

# Boxplot
plt.subplot(1, 2, 1)
sns.boxplot(x='species', y='petal_width', data=data, palette='coolwarm')
plt.title('Petal Width Boxplot by Species')
plt.xlabel('Species')
plt.ylabel('Petal Width (cm)')
plt.grid(True)
plt.savefig("petal_width_boxplot.png", dpi=300)

# Barplot for mean and median petal width
plt.subplot(1, 2, 2)
species_stats.plot(kind='bar', colormap='viridis', ax=plt.gca())
plt.title('Average & Median Petal Width by Species')
plt.xlabel('Species')
plt.ylabel('Petal Width (cm)')
plt.xticks(rotation=0)
plt.grid(True)
plt.savefig("petal_width_barplot.png", dpi=300)

plt.tight_layout()
plt.show()


