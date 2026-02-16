import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].median())

# Select important numeric columns
cols = ['Survived', 'Pclass', 'Age', 'Fare', 'SibSp', 'Parch']

# Create pairplot
sns.pairplot(df[cols], hue='Survived')

plt.show()
