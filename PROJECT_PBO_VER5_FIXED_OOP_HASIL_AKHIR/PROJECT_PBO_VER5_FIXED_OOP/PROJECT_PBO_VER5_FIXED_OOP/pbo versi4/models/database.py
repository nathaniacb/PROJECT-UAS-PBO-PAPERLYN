import os
import mysql.connector

def get_db_connection():
    try:
        db_name = os.environ.get('DB_NAME', 'penjualan')
        print(f"[db] Using database: {db_name}")
        conn = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', ''),
            database=db_name,
            buffered=True,
        )
        return conn

    except mysql.connector.Error as err:
        print(f"DB connection error: {err}")
        return None