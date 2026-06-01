from database.connection import query_db, execute_db

def get_user_by_email(email):
    return query_db('SELECT * FROM users WHERE email = ?', (email,), one=True)

def get_user_by_id(user_id):
    return query_db('SELECT * FROM users WHERE id = ?', (user_id,), one=True)

def create_user(name, email, password_hash, role='student'):
    return execute_db(
        'INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)',
        (name, email, password_hash, role)
    )

def get_all_users():
    return query_db('SELECT * FROM users ORDER BY created_at DESC')
