import mysql.connector
import pandas as pd
import urllib.parse



def get_db_connection():
    return mysql.connector.connect(
        host='localhost',      # Change as needed
        user='',      # Change as needed
        password='',  # Change as needed
        database='course.db'     # Change as needed
    )

def fetch_content():
    conn = get_db_connection()
    query = "SELECT id, title, category FROM content"  # Table and columns must exist
    df = pd.read_sql(query, conn)
    conn.close()
    return df
