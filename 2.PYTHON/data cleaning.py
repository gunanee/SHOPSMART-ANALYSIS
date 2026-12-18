import pandas as pd
from sql import customers, products, orders   

# 1. CLEAN
for col in ["customer_name", "gender", "city", "state"]:
    customers[col] = customers[col].str.strip()
for col in ["product_name", "category"]:
    products[col] = products[col].str.strip()
for col in ["payment_mode", "order_status"]:
    orders[col] = orders[col].str.strip()
orders["order_date"] = pd.to_datetime(orders["order_date"])

# check
print("Invalid dates:", orders["order_date"].isnull().sum())
print("Duplicate orders:", orders.drop(columns="order_id").duplicated().sum())

# 2. SAVE cleaned data (
orders.to_csv("cleaned_orders.csv", index=False)
customers.to_csv("cleaned_customers.csv", index=False)
products.to_csv("cleaned_products.csv", index=False)
print("Cleaned data saved successfully")

# 3. JOIN 
data = (orders.merge(products, on="product_id", validate="many_to_one")
              .merge(customers, on="customer_id", validate="many_to_one"))

# 4. NEW COLUMNS
data["sales_amount"] = data["unit_price"] * data["quantity"] * (1 - data["discount"])
data["total_cost"] = data["cost_price"] * data["quantity"]
data["profit"] = data["sales_amount"] - data["total_cost"]
data["profit_margin"] = data["profit"] / data["sales_amount"] * 100
data["year_month"] = data["order_date"].dt.to_period("M").astype(str)
data["is_lost"] = data["order_status"].isin(["Cancelled", "Returned"])

# 5. EXCEL
data.to_excel("ShopSmart.xlsx", index=False)
print("excel file saved successfully")
