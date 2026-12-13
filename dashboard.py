import sqlite3
import pandas as pd

conn = sqlite3.connect("superstore.db")
df = pd.read_sql("SELECT * FROM superstore", conn)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
profit_margin = total_profit / total_sales * 100

html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Sales and Customer Analysis Dashboard</title>
<style>
  body { font-family: Arial, sans-serif; background: #f4f6f8; margin: 0; padding: 20px; }
  h1 { text-align: center; color: #222; }
  .kpis { display: flex; gap: 15px; flex-wrap: wrap; justify-content: center; margin-bottom: 25px; }
  .card { background: white; padding: 18px 28px; border-radius: 10px; text-align: center; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
  .card .value { font-size: 26px; font-weight: bold; color: #1f77b4; }
  .card .label { color: #666; margin-top: 5px; }
  .charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 20px; }
  .chart { background: white; padding: 10px; border-radius: 10px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
  .chart img { width: 100%; }
  .insights { background: white; padding: 15px 30px; border-radius: 10px; margin-top: 25px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
</style>
</head>
<body>
  <h1>Sales and Customer Analysis Dashboard</h1>

  <div class="kpis">
    <div class="card"><div class="value">$__SALES__</div><div class="label">Total Sales</div></div>
    <div class="card"><div class="value">$__PROFIT__</div><div class="label">Total Profit</div></div>
    <div class="card"><div class="value">__ORDERS__</div><div class="label">Total Orders</div></div>
    <div class="card"><div class="value">__CUSTOMERS__</div><div class="label">Total Customers</div></div>
    <div class="card"><div class="value">__MARGIN__%</div><div class="label">Profit Margin</div></div>
  </div>

  <div class="charts">
    <div class="chart"><img src="sales_by_category.png"></div>
    <div class="chart"><img src="profit_by_region.png"></div>
    <div class="chart"><img src="profit_by_sub_category.png"></div>
    <div class="chart"><img src="top_10_customers.png"></div>
    <div class="chart"><img src="monthly_sales_trend.png"></div>
  </div>

  <div class="insights">
    <h2>Key Insights</h2>
    <ul>
      <li>Technology has the highest sales, followed by Furniture and Office Supplies.</li>
      <li>The West region earns the most profit, and the East is second.</li>
      <li>Tables, Bookcases and Supplies are losing money.</li>
      <li>Sales grow year over year, with a peak near the end of each year.</li>
    </ul>
  </div>
</body>
</html>
"""

html = html.replace("__SALES__", f"{total_sales:,.0f}")
html = html.replace("__PROFIT__", f"{total_profit:,.0f}")
html = html.replace("__ORDERS__", f"{total_orders:,}")
html = html.replace("__CUSTOMERS__", f"{total_customers:,}")
html = html.replace("__MARGIN__", f"{profit_margin:.2f}")

with open("dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)

print("dashboard.html is ready!")