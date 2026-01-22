import pyodbc

CONN_STR = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=vehicle_db;"
    "UID=vehicle_admin;"
    "PWD=Vehicle@123;"
)

def save_vehicle(label, color, plate):
    conn = pyodbc.connect(CONN_STR)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO dbo.vehicles (label, color, plate) VALUES (?, ?, ?)",
        (label, color, plate)
    )

    conn.commit()
    conn.close()
