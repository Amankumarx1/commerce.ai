from database.models import get_journal_entries_by_user

class TrialBalanceEngine:
    """Core Business Service for Trial Balance Extraction & Tallying"""
    @staticmethod
    def generate(user_id):
        entries = get_journal_entries_by_user(user_id)
        
        accounts = {}
        for entry in entries:
            title = entry['account_title'].replace('To ', '').strip()
            if title not in accounts:
                accounts[title] = {'debit': 0.0, 'credit': 0.0}
            accounts[title]['debit'] += entry['debit']
            accounts[title]['credit'] += entry['credit']
            
        tb_rows = []
        total_dr = 0.0
        total_cr = 0.0
        
        for title, totals in accounts.items():
            dr = totals['debit']
            cr = totals['credit']
            if dr > cr:
                bal = dr - cr
                tb_rows.append({'account_title': title, 'debit': round(bal, 2), 'credit': 0.0})
                total_dr += bal
            elif cr > dr:
                bal = cr - dr
                tb_rows.append({'account_title': title, 'debit': 0.0, 'credit': round(bal, 2)})
                total_cr += bal
                
        is_tally = abs(total_dr - total_cr) < 0.01
        return {
            'rows': tb_rows,
            'total_debit': round(total_dr, 2),
            'total_credit': round(total_cr, 2),
            'is_tally': is_tally,
            'difference': round(abs(total_dr - total_cr), 2)
        }
