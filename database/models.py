import sqlite3
from flask import g, current_app
import os

def _get_database_path():
    """Return the SQLite database path.
    On Vercel (read-only filesystem) we use /tmp/database.db which is
    writable and is pre-populated from the bundled seed DB by api/index.py.
    Locally we use database.db in the project root as before.
    """
    if os.environ.get('VERCEL'):
        return '/tmp/database.db'
    return os.path.join(current_app.root_path, 'database.db')

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db_path = _get_database_path()
        db = g._database = sqlite3.connect(db_path)
        db.row_factory = sqlite3.Row
    return db

def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    last_id = cur.lastrowid
    cur.close()
    return last_id

# User Models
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

# Classes Models
def get_all_classes():
    return query_db('''
        SELECT c.*, u.name as teacher_name 
        FROM classes c 
        JOIN users u ON c.teacher_id = u.id 
        ORDER BY c.created_at DESC
    ''')

def get_classes_by_teacher(teacher_id):
    return query_db('SELECT * FROM classes WHERE teacher_id = ?', (teacher_id,))

def get_classes_by_student(student_id):
    return query_db('''
        SELECT c.*, u.name as teacher_name 
        FROM classes c 
        JOIN student_classes sc ON c.id = sc.class_id 
        JOIN users u ON c.teacher_id = u.id
        WHERE sc.student_id = ?
    ''', (student_id,))

def create_class(name, code, teacher_id):
    return execute_db('INSERT INTO classes (name, code, teacher_id) VALUES (?, ?, ?)', (name, code, teacher_id))

def enroll_student(student_id, class_code):
    cls = query_db('SELECT id FROM classes WHERE code = ?', (class_code,), one=True)
    if cls:
        try:
            execute_db('INSERT INTO student_classes (student_id, class_id) VALUES (?, ?)', (student_id, cls['id']))
            return True
        except sqlite3.IntegrityError:
            return False # Already enrolled
    return False

# Assignments Models
def get_assignments_by_teacher(teacher_id):
    return query_db('SELECT * FROM assignments WHERE teacher_id = ? ORDER BY due_date ASC', (teacher_id,))

def get_all_assignments():
    return query_db('''
        SELECT a.*, u.name as teacher_name 
        FROM assignments a 
        JOIN users u ON a.teacher_id = u.id 
        ORDER BY a.due_date ASC
    ''')

def create_assignment(title, description, assignment_type, max_marks, due_date, teacher_id):
    return execute_db(
        'INSERT INTO assignments (title, description, assignment_type, max_marks, due_date, teacher_id) VALUES (?, ?, ?, ?, ?, ?)',
        (title, description, assignment_type, max_marks, due_date, teacher_id)
    )

# Progress Models
def get_student_progress(student_id):
    return query_db('SELECT * FROM student_progress WHERE student_id = ? ORDER BY completed_at DESC', (student_id,))

def record_progress(student_id, module_name, score):
    return execute_db(
        'INSERT INTO student_progress (student_id, module_name, score) VALUES (?, ?, ?)',
        (student_id, module_name, score)
    )

# Journal Entries Models
def get_journal_entries_by_user(user_id):
    return query_db('SELECT * FROM journal_entries WHERE user_id = ? ORDER BY entry_date ASC, id ASC', (user_id,))

def add_journal_entry(user_id, entry_date, account_title, debit, credit, description):
    return execute_db(
        'INSERT INTO journal_entries (user_id, entry_date, account_title, debit, credit, description) VALUES (?, ?, ?, ?, ?, ?)',
        (user_id, entry_date, account_title, debit, credit, description)
    )

# Question Bank Models
def get_questions_by_topic(topic):
    return query_db('SELECT * FROM questions WHERE topic = ?', (topic,))

def get_all_questions():
    return query_db('SELECT * FROM questions ORDER BY topic ASC')

def add_question(topic, question_text, opt_a, opt_b, opt_c, opt_d, correct, explanation):
    return execute_db(
        'INSERT INTO questions (topic, question_text, option_a, option_b, option_c, option_d, correct_option, explanation) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
        (topic, question_text, opt_a, opt_b, opt_c, opt_d, correct, explanation)
    )

# Ledger Models
def get_ledger_balances(user_id, financial_year_id=1):
    return query_db('SELECT * FROM ledger_balances WHERE user_id = ? AND financial_year_id = ?', (user_id, financial_year_id))

def update_ledger_balance(user_id, financial_year_id, account_title, closing_balance, closing_type):
    existing = query_db('SELECT id FROM ledger_balances WHERE user_id = ? AND financial_year_id = ? AND account_title = ?', 
                        (user_id, financial_year_id, account_title), one=True)
    if existing:
        return execute_db('UPDATE ledger_balances SET closing_balance = ?, closing_type = ?, last_updated = CURRENT_TIMESTAMP WHERE id = ?',
                          (closing_balance, closing_type, existing['id']))
    else:
        return execute_db('INSERT INTO ledger_balances (user_id, financial_year_id, account_title, closing_balance, closing_type) VALUES (?, ?, ?, ?, ?)',
                          (user_id, financial_year_id, account_title, closing_balance, closing_type))

# Voucher Models
def get_vouchers_by_user(user_id):
    return query_db('SELECT * FROM vouchers WHERE user_id = ? ORDER BY voucher_date DESC', (user_id,))

def create_voucher(voucher_number, user_id, financial_year_id, voucher_date, narration):
    return execute_db(
        'INSERT INTO vouchers (voucher_number, user_id, financial_year_id, voucher_date, narration) VALUES (?, ?, ?, ?, ?)',
        (voucher_number, user_id, financial_year_id, voucher_date, narration)
    )

def add_voucher_line(voucher_id, account_title, debit, credit):
    return execute_db(
        'INSERT INTO voucher_lines (voucher_id, account_title, debit, credit) VALUES (?, ?, ?, ?)',
        (voucher_id, account_title, debit, credit)
    )

def get_voucher_lines(voucher_id):
    return query_db('SELECT * FROM voucher_lines WHERE voucher_id = ?', (voucher_id,))

