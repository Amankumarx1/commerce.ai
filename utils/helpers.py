def format_currency(amount, currency_symbol='₹'):
    """Format amount as standard Indian/Global currency string."""
    try:
        return f"{currency_symbol}{amount:,.2f}"
    except:
        return f"{currency_symbol}{amount}"
