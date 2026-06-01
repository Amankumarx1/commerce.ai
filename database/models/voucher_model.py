from database.connection import query_db, execute_db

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
