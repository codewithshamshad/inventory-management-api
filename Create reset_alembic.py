import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS alembic_version")

conn.commit()
conn.close()

print("alembic_version table removed")