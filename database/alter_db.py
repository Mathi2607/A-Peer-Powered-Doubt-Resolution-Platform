import mysql.connector

# ---- Connect to MySQL ----
conn = mysql.connector.connect(
    host="localhost",
    user="root",           # your MySQL username
    password="DB!code@2025",  # your MySQL password
    database="doubt_resolution_platform"
)

cursor = conn.cursor()

# ---- Delete all users ----
cursor.execute("DELETE FROM users;")
cursor.execute("ALTER TABLE users AUTO_INCREMENT = 1;")

# ---- Delete all connections ----
cursor.execute("DELETE FROM connections;")
cursor.execute("ALTER TABLE connections AUTO_INCREMENT = 1;")

# ---- Delete all chats ----
cursor.execute("DELETE FROM chats;")
cursor.execute("ALTER TABLE chats AUTO_INCREMENT = 1;")

# ---- Delete all skills ----
cursor.execute("DELETE FROM skills;")
cursor.execute("ALTER TABLE skills AUTO_INCREMENT = 1;")

# ---- Commit changes and close connection ----
conn.commit()
conn.close()

print("All test data deleted and IDs reset successfully!")