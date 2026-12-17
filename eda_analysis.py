
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project folder
os.makedirs("outputs", exist_ok=True)

# Create sample sales dataset
np.random.seed(42)

n = 1000

data = {
    "Order_ID": range(1001, 1001 + n),
    "Date": pd.date_range("2025-01-01", periods=n, freq="D"),
    "Region": np.random.choice(
        ["North", "South", "East", "West"], n
    ),
    "Category": np.random.choice(
        ["Electronics", "Furniture", "Clothing", "Food"], n
    ),
    "Sales": np.random.randint(500, 15000, n),
    "Quantity": np.random.randint(1, 10, n),
    "Profit": np.random.randint(50, 4000, n)
}

df = pd.DataFrame(data)

# Save dataset
df.to_csv("outputs/sales_data.csv", index=False)

# 1. Dataset overview
print("\n--- DATASET OVERVIEW ---")
print(df.head())

print("\nDataset Shape:", df.shape)
print("\nData Types:")
print(df.dtypes)

# 2. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 4. Business insights
print("\n--- BUSINESS INSIGHTS ---")
print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Quantity:", df["Quantity"].sum())
print("Average Sales:", round(df["Sales"].mean(), 2))

print("\nSales by Region:")
print(df.groupby("Region")["Sales"].sum())

print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum())

# 5. Visualizations
sns.set_theme(style="whitegrid")

plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="Region", y="Sales", estimator="sum")
plt.title("Total Sales by Region")
plt.tight_layout()
plt.savefig("outputs/sales_by_region.png")
plt.close()

plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="Category", y="Sales", estimator="sum")
plt.title("Total Sales by Category")
plt.tight_layout()
plt.savefig("outputs/sales_by_category.png")
plt.close()

plt.figure(figsize=(9, 5))
sns.histplot(df["Sales"], kde=True)
plt.title("Sales Distribution")
plt.tight_layout()
plt.savefig("outputs/sales_distribution.png")
plt.close()

# Save summary
df.describe().to_csv("outputs/statistical_summary.csv")

print("\nEDA PROJECT COMPLETED SUCCESSFULLY!")
print("Check the outputs folder.")
