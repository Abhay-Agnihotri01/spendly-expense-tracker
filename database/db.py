import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'expense_tracker.db')


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    conn.commit()
    conn.close()


def seed_db():
    conn = get_db()
    existing = conn.execute('SELECT COUNT(*) as count FROM users').fetchone()
    if existing['count'] > 0:
        conn.close()
        return

    password_hash = generate_password_hash('demo123')
    conn.execute(
        'INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)',
        ('Demo User', 'demo@spendly.com', password_hash)
    )
    user = conn.execute('SELECT id FROM users WHERE email = ?', ('demo@spendly.com',)).fetchone()

    expenses = [
        (user['id'], 15.50, 'Food', '2026-05-01', 'Coffee and snack'),
        (user['id'], 45.00, 'Transport', '2026-05-03', 'Bus pass'),
        (user['id'], 120.00, 'Bills', '2026-05-05', 'Electricity'),
        (user['id'], 30.00, 'Health', '2026-07', 'Pharmacy'),
        (user['id'], 25.00, 'Entertainment', '2026-05-10', 'Movie ticket'),
        (user['id'], 89.99, 'Shopping', '2026-05-12', 'New shoes'),
        (user['id'], 12.00, 'Other', '2026-05-14', 'Misc purchase'),
        (user['id'], 55.00, 'Food', '2026-05-15', 'Groceries'),
    ]

    for exp in expenses:
        conn.execute(
            'INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)',
            exp
        )

    conn.commit()
    conn.close()