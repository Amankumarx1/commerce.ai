import re

def validate_journal_entry(entry_date, account_title, debit, credit):
    errors = []
    if not entry_date:
        errors.append("Entry date is required.")
    if not account_title or len(account_title.strip()) < 2:
        errors.append("Valid account title is required.")
    
    try:
        dr_val = float(debit) if debit else 0.0
        cr_val = float(credit) if credit else 0.0
        if dr_val < 0 or cr_val < 0:
            errors.append("Amounts cannot be negative.")
        if dr_val == 0 and cr_val == 0:
            errors.append("Either debit or credit amount must be provided.")
        if dr_val > 0 and cr_val > 0:
            errors.append("An entry line cannot have both debit and credit amounts.")
    except ValueError:
        errors.append("Debit and credit must be valid numbers.")

    return errors

def validate_transaction_tally(entries):
    """
    Validates that a complete journal voucher / transaction has equal debits and credits.
    """
    total_dr = sum(float(e.get('debit', 0)) for e in entries)
    total_cr = sum(float(e.get('credit', 0)) for e in entries)
    if abs(total_dr - total_cr) > 0.01:
        return False, f"Transaction does not tally. Total Debit ({total_dr}) != Total Credit ({total_cr})."
    return True, "Transaction tallies."

def validate_registration(name, email, password):
    errors = []
    if not name or len(name.strip()) < 3:
        errors.append("Name must be at least 3 characters long.")
    
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not email or not re.match(email_regex, email):
        errors.append("A valid email address is required.")
        
    if not password or len(password) < 6:
        errors.append("Password must be at least 6 characters long.")
        
    return errors
