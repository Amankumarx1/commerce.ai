def calculate_trial_balance(entries):
    """
    Calculates total debits and credits from a list of journal entries or ledger balances.
    """
    total_debit = sum(entry['debit'] for entry in entries if entry.get('debit'))
    total_credit = sum(entry['credit'] for entry in entries if entry.get('credit'))
    is_tally = abs(total_debit - total_credit) < 0.01
    return {
        'total_debit': round(total_debit, 2),
        'total_credit': round(total_credit, 2),
        'is_tally': is_tally,
        'difference': round(abs(total_debit - total_credit), 2)
    }

def calculate_ledger_balance(entries):
    """
    Calculates the balance for a specific T-account.
    """
    total_debit = sum(entry['debit'] for entry in entries if entry.get('debit'))
    total_credit = sum(entry['credit'] for entry in entries if entry.get('credit'))
    
    balance = abs(total_debit - total_credit)
    balance_type = 'Debit' if total_debit > total_credit else ('Credit' if total_credit > total_debit else 'Nil')
    
    return {
        'total_debit': round(total_debit, 2),
        'total_credit': round(total_credit, 2),
        'balance': round(balance, 2),
        'balance_type': balance_type
    }

def calculate_gst(amount, rate, is_interstate=False):
    """
    Calculates CGST, SGST, and IGST based on amount and tax rate.
    """
    gst_amount = amount * (rate / 100.0)
    if is_interstate:
        return {
            'cgst': 0.0,
            'sgst': 0.0,
            'igst': round(gst_amount, 2),
            'total_tax': round(gst_amount, 2),
            'total_amount': round(amount + gst_amount, 2)
        }
    else:
        half_gst = gst_amount / 2.0
        return {
            'cgst': round(half_gst, 2),
            'sgst': round(half_gst, 2),
            'igst': 0.0,
            'total_tax': round(gst_amount, 2),
            'total_amount': round(amount + gst_amount, 2)
        }

def calculate_depreciation(cost, salvage_value, life_years, method='straight_line', rate=10.0):
    """
    Calculates depreciation for an asset.
    """
    if method == 'straight_line':
        annual_depreciation = (cost - salvage_value) / float(life_years)
        return round(annual_depreciation, 2)
    elif method == 'written_down':
        first_year_dep = cost * (rate / 100.0)
        return round(first_year_dep, 2)
    return 0.0

def calculate_final_accounts(trial_balance_items, adjustments=None):
    """
    Calculates Gross Profit/Loss and Net Profit/Loss from trial balance items.
    Items expected format: [{'name': 'Sales', 'type': 'trading_cr', 'amount': 100000}, ...]
    """
    trading_dr = sum(item['amount'] for item in trial_balance_items if item['type'] == 'trading_dr')
    trading_cr = sum(item['amount'] for item in trial_balance_items if item['type'] == 'trading_cr')
    gross_profit = trading_cr - trading_dr

    pl_dr = sum(item['amount'] for item in trial_balance_items if item['type'] == 'pl_dr')
    pl_cr = sum(item['amount'] for item in trial_balance_items if item['type'] == 'pl_cr')
    
    if gross_profit > 0:
        pl_cr += gross_profit
    else:
        pl_dr += abs(gross_profit)

    net_profit = pl_cr - pl_dr

    assets = sum(item['amount'] for item in trial_balance_items if item['type'] == 'asset')
    liabilities = sum(item['amount'] for item in trial_balance_items if item['type'] == 'liability')

    # Add Net Profit to Capital (Liability side)
    if net_profit > 0:
        liabilities += net_profit
    else:
        liabilities -= abs(net_profit)

    return {
        'gross_profit': round(gross_profit, 2),
        'net_profit': round(net_profit, 2),
        'balance_sheet_total_assets': round(assets, 2),
        'balance_sheet_total_liabilities': round(liabilities, 2),
        'is_bs_tally': abs(assets - liabilities) < 0.01
    }
