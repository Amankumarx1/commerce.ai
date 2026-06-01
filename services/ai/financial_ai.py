from utils.ai_helper import get_ai_response

class FinancialAI:
    """Service for AI Financial Health Analysis & Strategic Recommendations"""
    @staticmethod
    def analyze_health(financial_data):
        return get_ai_response("Analyze the financial health of my business based on current ratios and comparative statements", "Financial Intelligence")
