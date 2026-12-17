
import pandas as pd
import os

df = pd.read_csv("outputs/sales_data.csv")

os.makedirs("outputs", exist_ok=True)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
avg_sales = df["Sales"].mean()

best_region = df.groupby("Region")["Sales"].sum().idxmax()
best_category = df.groupby("Category")["Sales"].sum().idxmax()

report = f"""
CODEALPHA - EXPLORATORY DATA ANALYSIS REPORT

1. Dataset Information
Total Records: {len(df)}
Total Columns: {len(df.columns)}

2. Key Performance Indicators
Total Sales: {total_sales}
Total Profit: {total_profit}
Total Orders: {total_orders}
Average Sales: {avg_sales:.2f}

3. Business Insights
Best Performing Region: {best_region}
Best Selling Category: {best_category}

4. Data Quality
Missing Values: {df.isnull().sum().sum()}
Duplicate Rows: {df.duplicated().sum()}

5. Conclusion
The dataset was analyzed using Python, Pandas,
Matplotlib and Seaborn. Regional and category
performance were evaluated to identify sales trends.
"""

with open("outputs/EDA_Final_Report.txt", "w") as f:
    f.write(report)

print(report)
print("EDA FINAL REPORT CREATED SUCCESSFULLY!")
