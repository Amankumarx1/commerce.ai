from database.connection import query_db, execute_db

def get_ledger_balances(user_id, financial_year_id=1):
    return query_db('SELECT * FROM ledger_balances WHERE user_id = ? AND financial_year_id = ?', (user_id, financial_year_id))

def update_ledger_balance(user_id, financial_year_id, account_title, closing_balance, closing_type):
    # Check if exists
    existing = query_db('SELECT id FROM ledger_balances WHERE user_id = ? AND financial_year_id = ? AND account_title = ?', 
                        (user_id, financial_year_id, account_title), one=True)
    if existing:
        return execute_db('UPDATE ledger_balances SET closing_balance = ?, closing_type = ?, last_updated = CURRENT_TIMESTAMP WHERE id = ?',
                          (closing_balance, closing_type, existing['id']))
    else:
        return execute_db('INSERT INTO ledger_balances (user_id, financial_year_id, account_title, closing_balance, closing_type) VALUES (?, ?, ?, ?, ?)',
                          (user_id, financial_year_id, account_title, closing_balance, closing_type))

def get_journal_entries_by_user(user_id):
    return query_db('SELECT * FROM journal_entries WHERE user_id = ? ORDER BY entry_date ASC, id ASC', (user_id,))

def add_journal_entry(user_id, entry_date, account_title, debit, credit, description):
    return execute_db(
        'INSERT INTO journal_entries (user_id, entry_date, account_title, debit, credit, description) VALUES (?, ?, ?, ?, ?, ?)',
        (user_id, entry_date, account_title, debit, credit, description)
    )
