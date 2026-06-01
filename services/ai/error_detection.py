from utils.ai_helper import get_ai_response

class ErrorDetection:
    """Service for AI Anomaly Detection & Suggested Rectification Entries"""
    @staticmethod
    def detect(user_books_context):
        return get_ai_response("Detect accounting mistakes in my books and suggest rectification entries", user_books_context)
