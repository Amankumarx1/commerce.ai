from utils.calculations import calculate_gst

class GSTEngine:
    """Core Business Service for GST Calculation & ITC Set-Off"""
    @staticmethod
    def calculate(amount, rate, supply_type='intra'):
        return calculate_gst(amount, rate, supply_type)
