import sqlite3

connection = sqlite3.connect(
    "data/career.db"
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    career_goal TEXT
)
""")

connection.commit()
connection.close()

print("Database Created Successfully")