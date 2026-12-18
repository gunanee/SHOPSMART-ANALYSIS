
import pandas as pd
from sql import conn

# Get data from MySQL
query = """
SELECT
    orders.order_id,
    orders.order_date,
    orders.customer_id,
    orders.product_id,
    orders.quantity,
    orders.discount,
    orders.payment_mode,
    orders.order_status,
    products.product_name,
    products.category,
    products.unit_price,
    products.cost_price,
    customers.customer_name,
    customers.gender,
    customers.age,
    customers.city,
    customers.state
FROM orders
JOIN products ON orders.product_id = products.product_id
JOIN customers ON orders.customer_id = customers.customer_id
"""
data = pd.read_sql(query, conn)


# Calculate Sales and Profit
data["order_date"] = pd.to_datetime(data["order_date"])
data["sales"] = data["unit_price"] * data["quantity"] * (1 - data["discount"])
data["profit"] = data["sales"] - data["cost_price"] * data["quantity"]


# BQ1 - Total Orders, Sales and Profit
print("Overall Performance")
print("Total Orders:", data["order_id"].nunique())
print("Total Sales:", round(data["sales"].sum(), 2))
print("Total Profit:", round(data["profit"].sum(), 2))


# BQ2 - Category Sales and Profit
print("Category Analysis")
category = data.groupby("category")[["sales", "profit"]].sum()
print(category.sort_values("sales", ascending=False))


# BQ3 - High Sales, Low Profit Products
print("Product Analysis")
data["product_name"] = data["product_name"].str.replace(r" Model \d+", "", regex=True)
product = data.groupby("product_name")[["sales", "profit"]].sum()
print(product)

# BQ4 - City Orders and Revenue
print("City Analysis")
city = data.groupby("city").agg(
    orders=("order_id", "nunique"),
    revenue=("sales", "sum")
)
print(city.sort_values("orders", ascending=False))


# BQ5 - Top 10 Customers
print("Top 10 Customers")
customer = data.groupby("customer_id")["sales"].sum()
print(customer.sort_values(ascending=False).head(10))


# BQ6 - Delivered, Cancelled and Returned Orders
print("Order Status")
status = data[data["order_status"].isin(
    ["Delivered", "Cancelled", "Returned"]
)]

print(status.groupby("order_status")["order_id"].nunique())


# BQ7 - Monthly Sales
print("Monthly Sales")
data["month"] = data["order_date"].dt.to_period("M")

monthly_sales = data.groupby("month")["sales"].sum()

print(monthly_sales)


# BQ8 - Repeat Customers
print("Repeat Customers")
orders_count = data.groupby("customer_id")["order_id"].nunique()
print("Customers with more than one order:")
print(orders_count[orders_count > 1])
print("Repeat Customers %:",
      round((orders_count > 1).mean() * 100, 2))


# Save Analysis Data
data.to_csv("sales.csv", index=False)
category.to_csv("category.csv")
product.to_csv("product.csv")
city.to_csv("city.csv")
customer.to_csv("customer.csv")
monthly_sales.to_csv("month.csv")

print("\nAll Analysis Completed Successfully!")
