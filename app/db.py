import sqlite3
from contextlib import contextmanager
from .config import DB_PATH

SCHEMA = '''
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS documents (
 id INTEGER PRIMARY KEY, title TEXT NOT NULL, original_name TEXT NOT NULL, stored_name TEXT NOT NULL UNIQUE,
 author TEXT, week TEXT, uploaded_at TEXT NOT NULL, text_hash TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'ready');
CREATE TABLE IF NOT EXISTS keywords (
 id INTEGER PRIMARY KEY, label TEXT NOT NULL UNIQUE, field TEXT NOT NULL, color TEXT NOT NULL, is_country INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS document_keywords (
 document_id INTEGER NOT NULL REFERENCES documents(id) ON DELETE CASCADE, keyword_id INTEGER NOT NULL REFERENCES keywords(id) ON DELETE CASCADE,
 score REAL NOT NULL, rank INTEGER NOT NULL, PRIMARY KEY(document_id, keyword_id));
CREATE TABLE IF NOT EXISTS audit_log (
 id INTEGER PRIMARY KEY, event TEXT NOT NULL, detail TEXT, created_at TEXT NOT NULL);
'''

@contextmanager
def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    try:
        yield con
        con.commit()
    finally: con.close()

def init_db():
    with connect() as con: con.executescript(SCHEMA)
