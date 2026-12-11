import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Define column names
columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

# Load the dataset from the URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
data = pd.read_csv(url, names=columns)

# Compute correlation between sepal length and petal length
correlation = data['sepal_length'].corr(data['petal_length'])

# Display correlation
print(f"Correlation between sepal length and petal length: {correlation:.2f}")

# Scatter plot
plt.figure(figsize=(8, 6))
sns.scatterplot(x=data['sepal_length'], y=data['petal_length'], hue=data['species'], palette='viridis')
plt.title('Sepal Length vs Petal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.grid(True)

# Save plot
plt.savefig("sepal_petal_scatter.png")
plt.show()
