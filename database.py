"""SQLite setup and connection helpers."""
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name('database.db')


def connect():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row  # Access columns by name.
    db.execute('PRAGMA foreign_keys = ON')
    return db


def init_db():
    db = connect()
    with db:
        db.executescript('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS resumes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                resume_data TEXT NOT NULL,
                template TEXT NOT NULL DEFAULT 'classic',
                color TEXT NOT NULL DEFAULT '#244e91',
                font_size INTEGER NOT NULL DEFAULT 12,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
        ''')
    db.close()
