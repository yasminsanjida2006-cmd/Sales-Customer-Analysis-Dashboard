import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("superstore.db")

df = pd.read_sql("SELECT * FROM superstore", conn)

# Chart 1: Sales by Category
sales_by_category = df.groupby("Category")["Sales"].sum()
sales_by_category.plot(kind="bar")
plt.title("Total Sales by Category")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.close()

# Chart 2: Profit by Region
profit_by_region = df.groupby("Region")["Profit"].sum()
profit_by_region.plot(kind="bar", color="green")
plt.title("Total Profit by Region")
plt.ylabel("Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("profit_by_region.png")
plt.close()

# Chart 3: Profit by Sub-Category
profit_by_sub = df.groupby("Sub-Category")["Profit"].sum().sort_values()
profit_by_sub.plot(kind="barh", color="orange")
plt.title("Total Profit by Sub-Category")
plt.xlabel("Profit")
plt.tight_layout()
plt.savefig("profit_by_sub_category.png")
plt.close()

# Chart 4: Top 10 Customers by Sales
top_customers = df.groupby("Customer ID")["Sales"].sum().sort_values(ascending=False).head(10)
top_customers.sort_values().plot(kind="barh", color="purple")
plt.title("Top 10 Customers by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("top_10_customers.png")
plt.close()

# Chart 5: Monthly Sales Trend
df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed")
print("Missing dates:", df["Order Date"].isna().sum())

monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()
print(monthly_sales)

monthly_sales.plot(kind="line", marker="o", color="red")
plt.title("Monthly Sales Trend")
plt.ylabel("Sales")
plt.xlabel("Month")
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()