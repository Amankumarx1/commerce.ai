from flask import Blueprint, request, jsonify, session
from database.models.ledger_model import add_journal_entry
from utils.validations import validate_journal_entry

accounting_api = Blueprint('accounting_api', __name__)

@accounting_api.route('/api/accounting/journal', methods=['POST'])
def api_post_journal():
    data = request.json
    entry_date = data.get('entry_date')
    account_title = data.get('account_title')
    debit = data.get('debit', 0.0)
    credit = data.get('credit', 0.0)
    description = data.get('description', '')

    errors = validate_journal_entry(entry_date, account_title, debit, credit)
    if errors:
        return jsonify({'success': False, 'errors': errors}), 400

    add_journal_entry(session.get('user_id', 1), entry_date, account_title, float(debit), float(credit), description)
    return jsonify({'success': True, 'message': 'Journal entry added successfully!'})
