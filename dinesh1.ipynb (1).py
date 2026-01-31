import pandas as pd
import sqlite3

orders = pd.read_csv("orders.csv")

users = pd.read_json("users.json")


conn = sqlite3.connect(":memory:")

with open("restaurants.sql", "r") as file:
    sql_script = file.read()

conn.executescript(sql_script)

restaurants = pd.read_sql(
    "SELECT * FROM restaurants",
    conn
)

orders_users = orders.merge(
    users,
    on="user_id",
    how="left"
)


final_df = orders_users.merge(
    restaurants,
    on="restaurant_id",
    how="left"
)


final_df.to_csv(
    "final_food_delivery_dataset.csv",
    index=False
)

print("✅ final_food_delivery_dataset.csv created successfully!")
