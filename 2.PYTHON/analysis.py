import pandas as pd
from sql import conn
data= """SELECT * FROM orders JOIN products ON orders.product_id = products.product_id"""
data = pd.read_sql(data, conn)
print(data.head())

# total amount
data['sales_amount'] = data['unit_price'] * data['quantity'] * (1 - data['discount'])
print(data['sales_amount'].head())
# total cost
data['total_cost'] = data['cost_price'] * data['quantity']
print(data['total_cost'].head())
# total profit
data['profit'] = data['sales_amount'] - data['total_cost']
print(data['profit'].head())
# profit margin
data['profit_margin'] = (data['profit'] / data['sales_amount']) * 100
print(data['profit_margin'].head())


