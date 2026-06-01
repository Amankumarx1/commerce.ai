from database.models.business_model import log_business_transaction

class BusinessSimulator:
    """Service for Executing Live Business Actions & Triggering ERP Workflow"""
    @staticmethod
    def execute_action(user_id, action_type, amount, description):
        return log_business_transaction(user_id, action_type, amount, description, '{}')
