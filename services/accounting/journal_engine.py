from utils.validations import validate_journal_entry
from database.models import add_journal_entry, get_journal_entries_by_user

class JournalEngine:
    """Core Business Service for Journalizing Transactions"""
    @staticmethod
    def get_entries(user_id):
        return get_journal_entries_by_user(user_id)

    @staticmethod
    def validate(entry_date, account_title, debit, credit):
        return validate_journal_entry(entry_date, account_title, debit, credit)

    @staticmethod
    def post_entry(user_id, entry_date, account_title, debit, credit, description):
        errors = validate_journal_entry(entry_date, account_title, debit, credit)
        if errors:
            raise ValueError(", ".join(errors))
        return add_journal_entry(user_id, entry_date, account_title, float(debit), float(credit), description)
