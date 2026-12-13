import sqlite3
import pandas as pd

conn = sqlite3.connect("superstore.db")
df = pd.read_sql("SELECT * FROM superstore", conn)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
profit_margin = total_profit / total_sales * 100

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Profit Margin:", round(profit_margin, 2), "%")