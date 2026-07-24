import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
df = pd.read_excel('ApexPlanet_DataAnalytics_Dataset.xlsx')

print("--- Descriptive Statistics ---")
print(df.describe())
print(df.describe(include='object'))

# 2. Univariate Analysis (Distribution & Counts)
plt.figure(figsize=(8, 5))
sns.histplot(df['Age'].dropna(), bins=15, kde=True, color='skyblue')
plt.title('Customer Age Distribution')
plt.show()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Category', palette='Set2')
plt.title('Total Orders by Category')
plt.show()

# 3. Multivariate Analysis (Relationships & Correlation)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Quantity', y='Total_Sales', hue='Category', palette='Set1')
plt.title('Quantity vs Total Sales by Category')
plt.show()

plt.figure(figsize=(6, 5))
# Correlation sirf numerical columns ke beech
corr = df[['Age', 'Quantity', 'Unit_Price', 'Total_Sales']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap')
plt.show()