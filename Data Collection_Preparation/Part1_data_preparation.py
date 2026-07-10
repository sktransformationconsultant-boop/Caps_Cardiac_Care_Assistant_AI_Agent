import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import sweetviz as sv



# Load dataset
df = pd.read_csv("heart.csv")

# Drop duplicates
df = df.drop_duplicates()

# Check for missing values
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("heart_cleaned.csv", index=False)

# Exploratory plots
sns.countplot(x="HeartDisease", data=df)
plt.title("Heart Disease Distribution")
plt.show()

sns.histplot(df["Age"], bins=20, kde=True)
plt.title("Age Distribution")
plt.show()


# Only numeric columns
numeric_df = df.select_dtypes(include=["number"])

# Correlation heatmap
plt.figure(figsize=(10,8))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap (Numeric Features)")
plt.show()


# Automated profiling
report = sv.analyze(df)
report.show_html("eda_report.html")


