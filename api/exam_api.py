from flask import Blueprint, request, jsonify, session

exam_api = Blueprint('exam_api', __name__)

@exam_api.route('/api/exam/submit', methods=['POST'])
def api_exam_submit():
    data = request.json
    # Simulated exam evaluation
    return jsonify({'success': True, 'score': 95, 'feedback': 'Excellent practical application'})
