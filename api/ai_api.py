from flask import Blueprint, request, jsonify, session
from utils.ai_helper import get_ai_response

ai_api = Blueprint('ai_api', __name__)

@ai_api.route('/api/ai/copilot', methods=['POST'])
def api_ai_copilot():
    data = request.json
    prompt = data.get('prompt')
    context = data.get('context', 'Accounting Copilot')
    res = get_ai_response(prompt, context)
    return jsonify({'response': res})
