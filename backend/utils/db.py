import mysql.connector

def get_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="DB!code@2025",
        database="doubt_resolution_platform"
    )

    if conn.is_connected():
        print("Connected to MySQL database")

    cursor = conn.cursor(dictionary=True)

    return conn, cursor