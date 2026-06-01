from utils.ai_helper import get_ai_response

class VivaGenerator:
    """Service for Generating AI Viva Voce Questions & Evaluating Answers"""
    @staticmethod
    def generate_questions(topic="Final Accounts"):
        return get_ai_response(f"Generate 5 Viva questions on {topic}", "Viva Examiner")
