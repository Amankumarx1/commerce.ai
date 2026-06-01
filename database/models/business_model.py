from database.connection import query_db, execute_db

def get_business_transactions(user_id):
    return query_db('SELECT * FROM business_transactions WHERE user_id = ? ORDER BY created_at DESC', (user_id,))

def log_business_transaction(user_id, transaction_type, amount, description, impact_summary):
    return execute_db(
        'INSERT INTO business_transactions (user_id, transaction_type, amount, description, impact_summary) VALUES (?, ?, ?, ?, ?)',
        (user_id, transaction_type, amount, description, impact_summary)
    )

def get_companies():
    return query_db('SELECT * FROM companies ORDER BY created_at DESC')

def get_company_settings(company_id):
    return query_db('SELECT * FROM company_settings WHERE company_id = ?', (company_id,), one=True)
