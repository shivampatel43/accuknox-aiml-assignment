# Problem 3: Read a CSV file of users and put the data into a SQLite database
#
# The CSV file is expected to have two columns: name and email.

import csv
import sqlite3

# Step 1: Set up the database and table
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

# Step 2: Read the CSV file and insert each row
csv_file = "users.csv"

with open(csv_file, newline="") as f:
    reader = csv.DictReader(f)

    count = 0
    for row in reader:
        name = row["name"]
        email = row["email"]

        # skip a row if name or email is empty
        if name == "" or email == "":
            print("Skipping row, missing data:", row)
            continue

        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        count = count + 1

conn.commit()
print("Inserted", count, "users into the database")

# Step 3: Show what is in the database now
print("\nUsers in the database:")
cursor.execute("SELECT name, email FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row[0], "-", row[1])

conn.close()
