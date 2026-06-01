from utils.calculations import calculate_final_accounts

class FinalAccountsEngine:
    """Core Business Service for Final Accounts Generation"""
    @staticmethod
    def calculate(items):
        """
        Calculates Gross Profit/Loss and Net Profit/Loss from trial balance items.
        items: list of {'name': str, 'type': str, 'amount': float}
        """
        return calculate_final_accounts(items)
