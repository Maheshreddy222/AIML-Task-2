import pandas as pd

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")

# Handle missing values first
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# ================================
# Summary statistics for numerical columns
# ================================
print("Summary Statistics:")
print(df.describe())

# ================================
# Mean
# ================================
print("\nMean:")
print(df.mean(numeric_only=True))

# ================================
# Median
# ================================
print("\nMedian:")
print(df.median(numeric_only=True))

# ================================
# Standard Deviation
# ================================
print("\nStandard Deviation:")
print(df.std(numeric_only=True))

# ================================
# Variance
# ================================
print("\nVariance:")
print(df.var(numeric_only=True))
