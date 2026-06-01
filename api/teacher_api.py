from flask import Blueprint, request, jsonify, session
from database.models import create_class

teacher_api = Blueprint('teacher_api', __name__)

@teacher_api.route('/api/teacher/class', methods=['POST'])
def api_teacher_class():
    data = request.json
    name = data.get('name')
    code = data.get('code')
    create_class(name, code, session.get('user_id', 2))
    return jsonify({'success': True, 'message': 'Class created successfully'})
