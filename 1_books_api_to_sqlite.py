# Problem 1: Fetch books from an API and save them in a SQLite database
#
# I used the Open Library API because it's free and doesn't need an API key.
# It gives back title, author and first publish year, which is what we need.

import requests
import sqlite3

# Step 1: Get data from the API
search_word = "python programming"
url = "https://openlibrary.org/search.json?q=" + search_word

response = requests.get(url)
data = response.json()

books = []
for item in data["docs"][:10]:   # just take the first 10 results
    title = item.get("title", "Unknown Title")

    if "author_name" in item:
        author = item["author_name"][0]   # just take the first author
    else:
        author = "Unknown Author"

    year = item.get("first_publish_year", "Unknown")

    books.append((title, author, year))

print("Got", len(books), "books from the API")

# Step 2: Save the data into SQLite
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year TEXT
)
""")

for book in books:
    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", book)

conn.commit()

# Step 3: Show what was saved
print("\nBooks stored in the database:")
cursor.execute("SELECT title, author, year FROM books")
rows = cursor.fetchall()

for row in rows:
    print(row[0], "-", row[1], "-", row[2])

conn.close()
