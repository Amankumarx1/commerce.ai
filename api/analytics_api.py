from flask import Blueprint, request, jsonify, session
from database.models.analytics_model import get_student_progress

analytics_api = Blueprint('analytics_api', __name__)

@analytics_api.route('/api/analytics/summary', methods=['GET'])
def api_analytics_summary():
    progress = get_student_progress(session.get('user_id', 1))
    return jsonify({'success': True, 'total_modules': len(progress)})
