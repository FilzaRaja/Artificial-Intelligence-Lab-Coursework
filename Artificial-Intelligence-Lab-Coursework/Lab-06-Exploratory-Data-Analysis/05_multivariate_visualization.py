import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Define column names
columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

# Load the dataset from the URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
data = pd.read_csv(url, names=columns)

# Pair plot visualization
sns.pairplot(data, hue='species', diag_kind='kde', palette='coolwarm')
plt.savefig("iris_pairplot.png", dpi=300)
plt.show()

# Correlation heatmap
plt.figure(figsize=(8, 6))
corr_matrix = data.corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title("Feature Correlation Heatmap")
plt.savefig("correlation_heatmap.png", dpi=300)
plt.show()

# Compute group statistics
species_stats = data.groupby('species')[['petal_length', 'petal_width']].mean()
print("Average Petal Measurements by Species:")
print(species_stats)

# Identify species with highest average petal length
max_species = species_stats['petal_length'].idxmax()
print(f"Species with highest average petal length: {max_species}, {species_stats.loc[max_species, 'petal_length']:.2f} cm")

# Bar plot visualization
species_stats.plot(kind='bar', colormap='viridis', figsize=(8, 6))
plt.title('Average Petal Measurements by Species')
plt.xlabel('Species')
plt.ylabel('Measurement (cm)')
plt.xticks(rotation=0)
plt.grid(True)
plt.savefig("petal_measurements_barplot.png", dpi=300)
plt.show()
