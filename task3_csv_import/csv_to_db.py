# Task 3: read users from a CSV, insert into SQLite. No CSV was given with
# the problem statement, so users.csv here is a small sample (5 rows) just
# so this is actually runnable end to end.

import csv
import sqlite3

CSV_PATH = "users.csv"
DB_PATH = "users.db"


def init_db(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)
    conn.commit()
    return conn


def read_users_from_csv(csv_path: str) -> list[dict]:
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]


def insert_users(conn: sqlite3.Connection, users: list[dict]) -> int:
    # OR IGNORE + UNIQUE email -> running this twice on the same file
    # won't create duplicate rows
    before = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    conn.executemany(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        [(u["name"], u["email"]) for u in users],
    )
    conn.commit()
    after = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    return after - before


def display_users(conn: sqlite3.Connection) -> None:
    rows = conn.execute("SELECT id, name, email FROM users ORDER BY id").fetchall()
    print(f"\n{len(rows)} users currently in {DB_PATH}:\n")
    print(f"{'ID':<4} {'Name':<20} {'Email'}")
    print("-" * 55)
    for row_id, name, email in rows:
        print(f"{row_id:<4} {name:<20} {email}")


def main():
    users = read_users_from_csv(CSV_PATH)
    print(f"Read {len(users)} rows from {CSV_PATH}.")

    conn = init_db(DB_PATH)
    inserted = insert_users(conn, users)
    print(f"Inserted {inserted} new row(s) (duplicates by email are skipped).")

    display_users(conn)
    conn.close()


if __name__ == "__main__":
    main()
