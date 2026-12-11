import pandas as pd

# Define column names
columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

# Load the dataset from the URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
data = pd.read_csv(url, names=columns)

# Display dataset information
print("Dataset Information:")
print(data.info())  # Column types and non-null counts

# Show the first 5 rows
print("\nFirst 5 rows of the dataset:")
print(data.head())

# Summary statistics
print("\nSummary Statistics:")
print(data.describe())  # Mean, min, max, etc.

# Compute insights
average_sepal_length = data["sepal_length"].mean()
species_counts = data["species"].value_counts()

# Print insights
print(f"\nAverage sepal length: {average_sepal_length:.2f} cm")
print("Samples per species:")
print(species_counts)
