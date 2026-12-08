import sqlite3
import os

# File Handling
filename = "example.txt"
with open(filename, 'w') as file:
    file.write("Sample text for file handling.")
with open(filename, 'r') as file:
    print("File content:", file.read())

# SQLite Database Handling
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)')
cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', ("Alice", 30))
cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', ("Bob", 25))
conn.commit()

# Query and print users
cursor.execute('SELECT * FROM users')
print("Users in the database:", cursor.fetchall())

# Cleanup
conn.close()
os.remove(filename)
print(f"{filename} has been deleted.")