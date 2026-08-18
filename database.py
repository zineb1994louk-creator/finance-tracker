import sqlite3
from datetime import date

DB_NAME = "finance.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT NOT NULL, amount REAL NOT NULL, category TEXT NOT NULL, description TEXT, type TEXT NOT NULL)")
    conn.commit()
    conn.close()


def add_transaction(amount, category, description, t_type, t_date=None):
    if t_date is None:
        t_date = date.today().isoformat()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO transactions (date, amount, category, description, type) VALUES (?, ?, ?, ?, ?)", (t_date, amount, category, description, t_type))
    conn.commit()
    conn.close()


def get_all_transactions():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    init_db()
    add_transaction(50.00, "Groceries", "Weekly shop", "expense")
    add_transaction(2000.00, "Salary", "August paycheck", "income")
    for row in get_all_transactions():
        print(row)
