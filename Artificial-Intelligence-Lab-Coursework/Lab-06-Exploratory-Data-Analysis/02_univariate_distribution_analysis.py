import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Define column names
columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

# Load the dataset from the URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
data = pd.read_csv(url, names=columns)

# Compute median sepal width
median_sepal_width = data['sepal_width'].median()

# Count samples below and above the threshold (3.5 cm)
below_threshold = (data['sepal_width'] < 3.5).sum()
above_threshold = (data['sepal_width'] >= 3.5).sum()

# Display computed statistics
print(f"Median sepal width: {median_sepal_width:.2f} cm")
print(f"Samples with sepal width < 3.5 cm: {below_threshold}")
print(f"Samples with sepal width ≥ 3.5 cm: {above_threshold}")

# Visualization
plt.figure(figsize=(12, 5))

# Histogram with KDE
plt.subplot(1, 2, 1)
sns.histplot(data['sepal_width'], kde=True, bins=20, color='skyblue')
plt.axvline(median_sepal_width, color='red', linestyle='dashed', label=f'Median: {median_sepal_width:.2f} cm')
plt.legend()
plt.title('Histogram of Sepal Width')
plt.xlabel('Sepal Width (cm)')
plt.ylabel('Count')

# Boxplot
plt.subplot(1, 2, 2)
sns.boxplot(x=data['sepal_width'], color='lightgreen')
plt.axvline(median_sepal_width, color='red', linestyle='dashed', label=f'Median: {median_sepal_width:.2f} cm')
plt.legend()
plt.title('Boxplot of Sepal Width')

# Save plots
plt.tight_layout()
plt.savefig("sepal_width_histogram.png")
plt.savefig("sepal_width_boxplot.png")
plt.show()
