import sqlite3
import os

DB_NAME = "data/career.db"

print(os.path.abspath(DB_NAME))


def create_user(name, email, career_goal):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users(name,email,career_goal)
        VALUES(?,?,?)
        """,
        (name, email, career_goal)
    )

    conn.commit()
    conn.close()


def get_users():

    conn = sqlite3.connect(DB_NAME)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    conn.close()

    return [dict(user) for user in users]

def delete_user(user_id):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,)
    )

    conn.commit()

    conn.close()

def get_user_by_id(user_id):
    conn = sqlite3.connect(DB_NAME)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE id=?",
        (user_id,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return dict(user)

    return None