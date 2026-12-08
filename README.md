# AccuKnox — AI Security Engineer Trainee — Assignment 1

Author: Giri Chowdari

## Folder structure

```
accuknox-assignment/
├── task1_books_api/
│   ├── fetch_books.py      # fetches books from a real public API, stores in SQLite
│   └── books.db            # generated after running the script
├── task2_scores_chart/
│   ├── scores_api.py       # a local mock API serving sample student scores
│   ├── fetch_scores_chart.py  # fetches from scores_api.py, computes average, draws bar chart
│   └── average_scores_chart.png  # generated after running the script
├── task3_csv_import/
│   ├── users.csv           # sample input data
│   ├── csv_to_db.py        # reads the CSV, inserts rows into SQLite
│   └── users.db            # generated after running the script
└── README.md                # this file
```

## How to run each task

**Task 1 — Books API → SQLite**
```
cd task1_books_api
pip install requests
python3 fetch_books.py
```

**Task 2 — Student scores API → bar chart**
(two processes: the mock API, then the client)
```
cd task2_scores_chart
pip install flask requests matplotlib
python3 scores_api.py          # leave this running
# in a second terminal:
python3 fetch_scores_chart.py
```

**Task 3 — CSV → SQLite**
```
cd task3_csv_import
python3 csv_to_db.py
```

## Assumptions made (documented per the problem statement's instruction)

1. **Books API (Task 1):** the problem statement didn't name a specific API, so I used the **Open Library Search API** (`https://openlibrary.org/search.json`) — a real, free, public REST API that needs no key and returns exactly the requested fields: title, author, and first-publish year.

2. **Student test-score API (Task 2):** a public API for student test scores doesn't really exist (it would be private school/exam data), so I built a tiny local REST API with Flask that serves a sample 10-student dataset as JSON. The chart-drawing script talks to it purely over HTTP — identical to how it would call any real third-party API.

3. **CSV file (Task 3):** no CSV was provided, so I included a small sample `users.csv` (5 rows of name + email) so the script is runnable end-to-end and reviewable as-is.

4. **Duplicate handling (Task 3):** used `INSERT OR IGNORE` with a `UNIQUE` constraint on email, so re-running the script on the same CSV doesn't create duplicate rows.

## Links to existing code (per the form's items 4 & 5)
- Most complex Python code: *(add your own GitHub link here — e.g. your RAG pipeline / multi-agent project)*
- Most complex database code: *(add your own GitHub link here — e.g. the Catalyst CRM migration work)*
