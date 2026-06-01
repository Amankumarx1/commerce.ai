DROP TABLE IF EXISTS student_progress;
DROP TABLE IF EXISTS journal_entries;
DROP TABLE IF EXISTS student_classes;
DROP TABLE IF EXISTS assignments;
DROP TABLE IF EXISTS questions;
DROP TABLE IF EXISTS classes;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'student', -- student, teacher, admin
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE classes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    code TEXT UNIQUE NOT NULL,
    teacher_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (teacher_id) REFERENCES users (id)
);

CREATE TABLE student_classes (
    student_id INTEGER NOT NULL,
    class_id INTEGER NOT NULL,
    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (student_id, class_id),
    FOREIGN KEY (student_id) REFERENCES users (id),
    FOREIGN KEY (class_id) REFERENCES classes (id)
);

CREATE TABLE assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    assignment_type TEXT NOT NULL, -- journal, ledger, final_accounts, quiz
    max_marks INTEGER DEFAULT 100,
    due_date TEXT,
    teacher_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (teacher_id) REFERENCES users (id)
);

CREATE TABLE student_progress (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    module_name TEXT NOT NULL,
    score INTEGER DEFAULT 0,
    completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES users (id)
);

CREATE TABLE journal_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    entry_date TEXT NOT NULL,
    account_title TEXT NOT NULL,
    debit REAL DEFAULT 0.0,
    credit REAL DEFAULT 0.0,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);

CREATE TABLE questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    topic TEXT NOT NULL,
    question_text TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_option TEXT NOT NULL, -- A, B, C, D
    explanation TEXT
);

-- ==========================================
-- ERP & SIMULATION TABLES (PHASE 3)
-- ==========================================
DROP TABLE IF EXISTS vouchers;
DROP TABLE IF EXISTS voucher_lines;
DROP TABLE IF EXISTS ledger_balances;
DROP TABLE IF EXISTS financial_years;
DROP TABLE IF EXISTS business_transactions;

CREATE TABLE financial_years (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year_code TEXT NOT NULL UNIQUE, -- e.g. FY2025-26
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    is_active INTEGER DEFAULT 1
);

CREATE TABLE vouchers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    voucher_number TEXT NOT NULL UNIQUE, -- e.g. JV-2026-001
    user_id INTEGER NOT NULL,
    financial_year_id INTEGER,
    voucher_date TEXT NOT NULL,
    narration TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (financial_year_id) REFERENCES financial_years (id)
);

CREATE TABLE voucher_lines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    voucher_id INTEGER NOT NULL,
    account_title TEXT NOT NULL,
    debit REAL DEFAULT 0.0,
    credit REAL DEFAULT 0.0,
    FOREIGN KEY (voucher_id) REFERENCES vouchers (id)
);

CREATE TABLE ledger_balances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    financial_year_id INTEGER,
    account_title TEXT NOT NULL,
    opening_balance REAL DEFAULT 0.0,
    opening_type TEXT DEFAULT 'Debit', -- Debit or Credit
    closing_balance REAL DEFAULT 0.0,
    closing_type TEXT DEFAULT 'Debit',
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (financial_year_id) REFERENCES financial_years (id)
);

CREATE TABLE business_transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    transaction_type TEXT NOT NULL, -- buy_inventory, sell_goods, pay_salary, etc.
    amount REAL DEFAULT 0.0,
    description TEXT,
    impact_summary TEXT, -- JSON string of accounting impact
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);

-- ==========================================
-- MULTI-COMPANY & ERP ECOSYSTEM TABLES (PHASE 4)
-- ==========================================
DROP TABLE IF EXISTS companies;
DROP TABLE IF EXISTS company_users;
DROP TABLE IF EXISTS company_settings;

CREATE TABLE companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    gstin TEXT UNIQUE,
    business_type TEXT NOT NULL DEFAULT 'Trading', -- Trading, Manufacturing, Service
    logo_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE company_users (
    company_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    role_in_company TEXT NOT NULL DEFAULT 'accountant', -- owner, accountant, auditor
    PRIMARY KEY (company_id, user_id),
    FOREIGN KEY (company_id) REFERENCES companies (id),
    FOREIGN KEY (user_id) REFERENCES users (id)
);

CREATE TABLE company_settings (
    company_id INTEGER PRIMARY KEY,
    currency_symbol TEXT DEFAULT '₹',
    financial_year_start TEXT DEFAULT '04-01',
    enable_gst INTEGER DEFAULT 1,
    enable_payroll INTEGER DEFAULT 1,
    enable_inventory INTEGER DEFAULT 1,
    FOREIGN KEY (company_id) REFERENCES companies (id)
);
