import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')

def seed_database():
    print("Initializing database...")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Read and execute schema
    with open(SCHEMA_PATH, 'r') as f:
        schema_script = f.read()
    cur.executescript(schema_script)
    conn.commit()

    print("Seeding initial data...")
    
    # 1. Users
    admin_pw = generate_password_hash('admin123')
    teacher_pw = generate_password_hash('teacher123')
    student_pw = generate_password_hash('student123')
    parent_pw = generate_password_hash('parent123')

    users = [
        ('Admin User', 'admin@accounts.com', admin_pw, 'admin'),
        ('Prof. Sharma', 'teacher@accounts.com', teacher_pw, 'teacher'),
        ('Aman Kumar', 'student@accounts.com', student_pw, 'student'),
        ('Rohan Gupta', 'rohan@accounts.com', student_pw, 'student'),
        ('Parent User', 'parent@accounts.com', parent_pw, 'parent')
    ]
    cur.executemany('INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)', users)
    conn.commit()

    # 2. Classes
    classes = [
        ('Financial Accounting I', 'ACC101', 2),
        ('Advanced Corporate Accounting', 'ACC202', 2),
        ('GST & Taxation Fundamentals', 'GST301', 2)
    ]
    cur.executemany('INSERT INTO classes (name, code, teacher_id) VALUES (?, ?, ?)', classes)
    conn.commit()

    # 3. Student Classes
    student_classes = [
        (3, 1),
        (3, 2),
        (4, 1)
    ]
    cur.executemany('INSERT INTO student_classes (student_id, class_id) VALUES (?, ?)', student_classes)
    conn.commit()

    # 4. Assignments
    assignments = [
        ('Journalizing Practice Set 1', 'Record 5 basic business transactions in journal format.', 'journal', 50, '2026-06-01', 2),
        ('Ledger Posting & Balancing', 'Post journal entries to T-accounts and extract closing balances.', 'ledger', 100, '2026-06-10', 2),
        ('Final Accounts Preparation', 'Prepare Trading, P&L Account, and Balance Sheet from given Trial Balance.', 'final_accounts', 100, '2026-06-25', 2)
    ]
    cur.executemany('INSERT INTO assignments (title, description, assignment_type, max_marks, due_date, teacher_id) VALUES (?, ?, ?, ?, ?, ?)', assignments)
    conn.commit()

    # 5. Student Progress
    progress = [
        (3, 'Journal Entries Basics', 85),
        (3, 'Ledger Balancing', 90),
        (4, 'Journal Entries Basics', 70)
    ]
    cur.executemany('INSERT INTO student_progress (student_id, module_name, score) VALUES (?, ?, ?)', progress)
    conn.commit()

    # 6. Journal Entries (Sample for student 3)
    journal_entries = [
        (3, '2026-05-01', 'Cash A/c', 500000.0, 0.0, 'Started business with cash'),
        (3, '2026-05-01', 'Capital A/c', 0.0, 500000.0, 'Started business with cash'),
        (3, '2026-05-02', 'Purchases A/c', 150000.0, 0.0, 'Purchased goods for cash'),
        (3, '2026-05-02', 'Cash A/c', 0.0, 150000.0, 'Purchased goods for cash'),
        (3, '2026-05-05', 'Cash A/c', 80000.0, 0.0, 'Sold goods for cash'),
        (3, '2026-05-05', 'Sales A/c', 0.0, 80000.0, 'Sold goods for cash')
    ]
    cur.executemany('INSERT INTO journal_entries (user_id, entry_date, account_title, debit, credit, description) VALUES (?, ?, ?, ?, ?, ?)', journal_entries)
    conn.commit()

    # 7. Questions
    questions = [
        ('journal', 'What is the rule for Real Accounts?', 'Debit what comes in, Credit what goes out', 'Debit all expenses, Credit all incomes', 'Debit the receiver, Credit the giver', 'None of the above', 'A', 'Real accounts relate to assets. The rule is Debit what comes in, Credit what goes out.'),
        ('journal', 'Which account is debited when goods are purchased for cash?', 'Cash A/c', 'Purchases A/c', 'Capital A/c', 'Creditor A/c', 'B', 'Purchases is an expense/asset increase, so it is debited.'),
        ('ledger', 'What does the term c/d stand for in ledger balancing?', 'Carried down', 'Brought down', 'Cash debit', 'Credit down', 'A', 'c/d stands for carried down, representing the closing balance of an account.'),
        ('trial_balance', 'A Trial Balance is prepared to check:', 'Mathematical accuracy of books', 'Profit or loss', 'Financial position', 'Tax liability', 'A', 'Trial balance ensures total debits equal total credits, proving mathematical accuracy.'),
        ('gst', 'IGST is levied on:', 'Intra-state sales', 'Inter-state sales', 'Import of goods', 'Both B and C', 'D', 'Integrated GST (IGST) is levied on inter-state supplies as well as imports.')
    ]
    cur.executemany('INSERT INTO questions (topic, question_text, option_a, option_b, option_c, option_d, correct_option, explanation) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', questions)
    conn.commit()

    # 8. Financial Years
    cur.execute('INSERT INTO financial_years (year_code, start_date, end_date, is_active) VALUES (?, ?, ?, ?)', ('FY2025-26', '2025-04-01', '2026-03-31', 1))
    conn.commit()

    # 9. Vouchers & Voucher Lines
    cur.execute('INSERT INTO vouchers (voucher_number, user_id, financial_year_id, voucher_date, narration) VALUES (?, ?, ?, ?, ?)', ('JV-2026-001', 3, 1, '2026-05-01', 'Being business started with cash'))
    voucher_id = cur.lastrowid
    cur.executemany('INSERT INTO voucher_lines (voucher_id, account_title, debit, credit) VALUES (?, ?, ?, ?)', [
        (voucher_id, 'Cash A/c', 500000.0, 0.0),
        (voucher_id, 'Capital A/c', 0.0, 500000.0)
    ])
    conn.commit()

    # 10. Ledger Balances
    cur.executemany('INSERT INTO ledger_balances (user_id, financial_year_id, account_title, opening_balance, opening_type, closing_balance, closing_type) VALUES (?, ?, ?, ?, ?, ?, ?)', [
        (3, 1, 'Cash A/c', 0.0, 'Debit', 430000.0, 'Debit'),
        (3, 1, 'Capital A/c', 0.0, 'Credit', 500000.0, 'Credit'),
        (3, 1, 'Purchases A/c', 0.0, 'Debit', 150000.0, 'Debit'),
        (3, 1, 'Sales A/c', 0.0, 'Credit', 80000.0, 'Credit')
    ])
    conn.commit()

    # 11. Business Transactions
    cur.executemany('INSERT INTO business_transactions (user_id, transaction_type, amount, description, impact_summary) VALUES (?, ?, ?, ?, ?)', [
        (3, 'buy_inventory', 150000.0, 'Purchased inventory for cash', '{"debit": "Purchases A/c", "credit": "Cash A/c", "amount": 150000.0}'),
        (3, 'sell_goods', 80000.0, 'Sold goods for cash', '{"debit": "Cash A/c", "credit": "Sales A/c", "amount": 80000.0}')
    ])
    conn.commit()

    # 12. Companies & Settings
    cur.executemany('INSERT INTO companies (name, gstin, business_type) VALUES (?, ?, ?)', [
        ('Accounts.AI Global Ltd.', '29ABCDE1234F1Z5', 'Trading'),
        ('Fintech Edu Labs Pvt.', '27XYZDE5678G2Z3', 'Service')
    ])
    conn.commit()

    cur.executemany('INSERT INTO company_users (company_id, user_id, role_in_company) VALUES (?, ?, ?)', [
        (1, 3, 'owner'),
        (2, 3, 'accountant'),
        (1, 4, 'accountant')
    ])
    conn.commit()

    cur.executemany('INSERT INTO company_settings (company_id, currency_symbol, financial_year_start) VALUES (?, ?, ?)', [
        (1, '₹', '04-01'),
        (2, '$', '01-01')
    ])
    conn.commit()

    conn.close()
    print("Database seeding completed successfully!")

if __name__ == '__main__':
    seed_database()
