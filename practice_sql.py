import sqlite3

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS pens (id INTEGER PRIMARY KEY, color TEXT)")
cur.execute("INSERT INTO pens (color) VALUES (?)", ("blue",))
conn.commit()

cur.execute("SELECT * FROM pens")
print(cur.fetchall())

conn.close()
