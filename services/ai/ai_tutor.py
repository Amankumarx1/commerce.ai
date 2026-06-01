from utils.ai_helper import get_ai_response

class AITutor:
    """Service for AI Pedagogical Tutoring & Contextual Explanations"""
    @staticmethod
    def ask(prompt, context="Accounting Lab"):
        return get_ai_response(prompt, context)
