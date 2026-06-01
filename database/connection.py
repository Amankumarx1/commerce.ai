import sqlite3
from flask import g, current_app
import os

DATABASE = 'database.db'

def get_db():
    """Get SQLite database connection for the current request context."""
    db = getattr(g, '_database', None)
    if db is None:
        db_path = os.path.join(current_app.root_path, DATABASE)
        db = g._database = sqlite3.connect(db_path)
        db.row_factory = sqlite3.Row
    return db

def close_connection(exception=None):
    """Close the SQLite database connection."""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    """Execute a query and fetch results."""
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    """Execute a write transaction and commit."""
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    last_id = cur.lastrowid
    cur.close()
    return last_id
