import pyodbc

CONN_STR = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"          # your server name
    "DATABASE=vehicle_db;"
    "UID=vehicle_admin;"
    "PWD=Vehicle@123;"
)

try:
    conn = pyodbc.connect(CONN_STR)
    print("✅ Connected Successfully!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)
