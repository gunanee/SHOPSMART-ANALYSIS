from sql import customers, products, orders
customers
print(customers.shape)
print(customers.columns)
print(customers.dtypes)
print(customers.head())
print(customers.describe())

# products
print(products)
print(products.shape)
print(products.dtypes)
print(products.head())
print(products.describe())


# orders
print(orders)
print(orders.shape)
print(orders.columns)
print(orders.dtypes)
print(orders.head())
print(orders.describe())


