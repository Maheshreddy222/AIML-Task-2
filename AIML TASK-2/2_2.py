# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].median())

# Select numeric columns
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

# print("Numeric columns:", numeric_cols)

# # ================================
# # Create Histograms
# # ================================
# for col in numeric_cols:
#     plt.figure()
#     plt.hist(df[col], bins=20)
#     plt.title(f"Histogram of {col}")
#     plt.xlabel(col)
#     plt.ylabel("Frequency")
#     plt.show()

# # ================================
# # Create Boxplots
# # ================================
# for col in numeric_cols:
#     plt.figure()
#     plt.boxplot(df[col])
#     plt.title(f"Boxplot of {col}")
#     plt.ylabel(col)
#     plt.show()

df.hist(figsize=(10,8))
plt.show()

df.boxplot(figsize=(10,8))
plt.show()
