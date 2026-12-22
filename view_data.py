
from database import get_connection
import pandas as pd

conn = get_connection()

print("\nCUSTOMERS")
customers = pd.read_sql_query(
    "SELECT * FROM customers", conn
)
print(customers.to_string(index=False))

print("\nACCOUNTS")
accounts = pd.read_sql_query(
    "SELECT * FROM accounts", conn
)
print(accounts.to_string(index=False))

print("\nTRANSACTIONS")
transactions = pd.read_sql_query(
    "SELECT * FROM transactions", conn
)
print(transactions.to_string(index=False))

conn.close()
