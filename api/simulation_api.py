from flask import Blueprint, request, jsonify, session
from database.models.business_model import log_business_transaction

simulation_api = Blueprint('simulation_api', __name__)

@simulation_api.route('/api/simulation/action', methods=['POST'])
def api_sim_action():
    data = request.json
    action_type = data.get('action_type')
    amount = data.get('amount', 0.0)
    description = data.get('description', '')
    
    log_business_transaction(session.get('user_id', 1), action_type, amount, description, '{}')
    return jsonify({'success': True, 'message': f'Business action {action_type} executed successfully!'})
