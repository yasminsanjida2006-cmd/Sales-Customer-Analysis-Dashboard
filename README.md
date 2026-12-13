# Sales and Customer Analysis Dashboard

**Live Dashboard:** https://yasminsanjida2006-cmd.github.io/Sales-Customer-Analysis-Dashboard/dashboard.html

<img width="1862" height="882" alt="image" src="https://github.com/user-attachments/assets/13416415-6119-4e8d-974d-847e32fa75b9" />

An end-to-end data analysis project on the Superstore dataset, using SQL and Python.

## Tools Used
- SQL (SQLite, DB Browser for SQLite)
- Python (pandas, matplotlib)
- HTML and CSS for the dashboard

## What I Did
1. Cleaned the Superstore dataset (9,993 rows) and loaded it into SQLite.
2. Wrote 9 SQL queries to answer business questions (see `queries.sql`).
3. Used pandas to calculate KPIs and matplotlib to build 5 charts (see `analysis.py`).
4. Combined the KPIs and charts into an HTML dashboard (see `dashboard.py` and `dashboard.html`).

## Key Numbers
- Total Sales: $2,296,919
- Total Profit: $286,409
- Total Orders: 5,009
- Total Customers: 793
- Profit Margin: 12.47%

## Key Insights
- Technology has the highest sales, followed by Furniture and Office Supplies.
- The West region earns the most profit, followed by the East.
- Copiers and Phones are the most profitable sub-categories.
- Tables, Bookcases and Supplies are losing money.
- Sales grow year over year, with a peak near the end of each year.

## Files
- `superstore.db`: the SQLite database
- `queries.sql`: SQL queries
- `analysis.py`: creates the charts
- `kpi.py`: calculates the KPIs
- `dashboard.py`: builds `dashboard.html`
- `dashboard.html`: the final dashboard
