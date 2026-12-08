# Task 1: fetch books from an API, store them in SQLite, print them back.
# No specific API was given in the problem statement, so I'm using Open
# Library's search endpoint (openlibrary.org) - it's free, needs no key,
# and gives title/author/year which is exactly what was asked for.

import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
SEARCH_QUERY = "python programming"
RESULT_LIMIT = 20
DB_PATH = "books.db"


def fetch_books_from_api(query: str, limit: int) -> list[dict]:
    params = {"q": query, "limit": limit}
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()  # bail out early if the API call failed
    payload = response.json()

    books = []
    for doc in payload.get("docs", []):
        # not every record has every field, so fall back instead of crashing
        title = doc.get("title", "Unknown title")
        authors = doc.get("author_name", ["Unknown author"])
        author = ", ".join(authors) if authors else "Unknown author"
        year = doc.get("first_publish_year", None)
        books.append({"title": title, "author": author, "publication_year": year})
    return books


def init_db(db_path: str) -> sqlite3.Connection:
    # sqlite3 is built into Python, db lives in a single file, nothing to install
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)
    conn.commit()
    return conn


def save_books(conn: sqlite3.Connection, books: list[dict]) -> None:
    # ? placeholders instead of f-string formatting -> avoids SQL injection
    conn.executemany(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        [(b["title"], b["author"], b["publication_year"]) for b in books],
    )
    conn.commit()


def display_books(conn: sqlite3.Connection) -> None:
    cursor = conn.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY id"
    )
    rows = cursor.fetchall()
    print(f"\n{len(rows)} books stored in {DB_PATH}:\n")
    print(f"{'ID':<4} {'Title':<45} {'Author':<25} {'Year'}")
    print("-" * 85)
    for row_id, title, author, year in rows:
        print(f"{row_id:<4} {title[:44]:<45} {author[:24]:<25} {year or '—'}")


def main():
    print(f"Fetching books for query: '{SEARCH_QUERY}' ...")
    books = fetch_books_from_api(SEARCH_QUERY, RESULT_LIMIT)
    print(f"Fetched {len(books)} books from Open Library API.")

    conn = init_db(DB_PATH)
    save_books(conn, books)
    display_books(conn)
    conn.close()


if __name__ == "__main__":
    main()
