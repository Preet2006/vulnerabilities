import sqlite3


def get_user_by_name(name):
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    cur.execute(query)
    return cur.fetchall()
