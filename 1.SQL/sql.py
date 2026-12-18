import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="mysql@1506",
    database="shopsmart_db"
)

if conn.is_connected():
    print("MySQL Connected Successfully")
else:
    print("MySQL Connection Failed")


  
import pandas as pd
customers=pd.read_sql("SELECT * FROM customers",conn)
products=pd.read_sql("SELECT * FROM products",conn)
orders= pd.read_sql("SELECT * FROM orders", conn)








