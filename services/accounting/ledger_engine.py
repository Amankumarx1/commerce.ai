from database.models import get_journal_entries_by_user, get_ledger_balances, update_ledger_balance

class LedgerEngine:
    """Core Business Service for Ledger Posting & Balancing"""
    @staticmethod
    def get_user_ledger(user_id, financial_year_id=1):
        return get_ledger_balances(user_id, financial_year_id)

    @staticmethod
    def post_and_balance(user_id, financial_year_id, account_title, closing_balance, closing_type):
        return update_ledger_balance(user_id, financial_year_id, account_title, closing_balance, closing_type)

    @staticmethod
    def get_ledger_summaries(user_id):
        entries = get_journal_entries_by_user(user_id)
        
        accounts = {}
        for entry in entries:
            title = entry['account_title'].replace('To ', '').strip()
            if title not in accounts:
                accounts[title] = {'debit': 0.0, 'credit': 0.0}
            accounts[title]['debit'] += entry['debit']
            accounts[title]['credit'] += entry['credit']
            
        ledger_summaries = []
        for title, totals in accounts.items():
            dr = totals['debit']
            cr = totals['credit']
            balance = abs(dr - cr)
            bal_type = 'Debit' if dr > cr else ('Credit' if cr > dr else 'Nil')
            ledger_summaries.append({
                'account_title': title,
                'total_debit': round(dr, 2),
                'total_credit': round(cr, 2),
                'balance': round(balance, 2),
                'balance_type': bal_type
            })
            
        return ledger_summaries
