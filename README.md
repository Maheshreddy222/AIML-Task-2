1️⃣ Summary Statistics

Summary statistics provide numerical insights such as:

Mean (average)

Median (middle value)

Standard deviation (spread)

Minimum and maximum values

Quartiles (25%, 50%, 75%)

Code:
import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].median())

# Summary statistics
print(df.describe())
print(df.mean(numeric_only=True))
print(df.median(numeric_only=True))
print(df.std(numeric_only=True))
Inference:

Average passenger age ≈ 29 years

Fare has high variation

Some features contain extreme values (outliers)

2️⃣ Histograms and Boxplots

Histograms show data distribution.
Boxplots help identify outliers.

Code:
import matplotlib.pyplot as plt

numeric_cols = df.select_dtypes(include=['int64','float64']).columns

# Histograms
df[numeric_cols].hist(figsize=(10,8))
plt.show()

# Boxplots
df[numeric_cols].boxplot(figsize=(10,8))
plt.show()
Inference:

Age mostly between 20–40

Fare is right-skewed

Outliers present in Fare and Age

3️⃣ Pairplot and Correlation Matrix

Pairplot shows relationships between features.
Correlation matrix shows strength of relationships.

Code:
import seaborn as sns

# Pairplot
sns.pairplot(df[['Survived','Pclass','Age','Fare','SibSp','Parch']], hue='Survived')
plt.show()

# Correlation matrix
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.show()
Inference:

Fare positively correlates with survival

Pclass negatively correlates with survival

Higher class → higher survival

4️⃣ Patterns, Trends, and Anomalies
Patterns:

Females survived more than males

First-class passengers survived more

High fare passengers survived more

Trends:

Survival increases with higher fare

Survival decreases with lower passenger class

Younger passengers survived more

Anomalies:

Extreme Fare values (outliers)

Extreme Age values (very old passengers)

5️⃣ Feature-Level Inferences from Visualizations
Important Feature Observations:
Sex

Strongest predictor of survival

Females survived more

Pclass

First class → highest survival

Third class → lowest survival

Fare

Higher fare → higher survival

Contains outliers

Age

Most passengers between 20–40

Moderate impact on survival

SibSp and Parch

Smaller families survived more

Large values are rare

📊 Feature Importance Ranking
Feature	Importance
Sex	⭐⭐⭐⭐⭐
Pclass	⭐⭐⭐⭐⭐
Fare	⭐⭐⭐⭐
Age	⭐⭐⭐
SibSp	⭐⭐
Parch	⭐⭐
