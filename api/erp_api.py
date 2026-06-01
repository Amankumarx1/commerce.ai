from flask import Blueprint, request, jsonify, session

erp_api = Blueprint('erp_api', __name__)

@erp_api.route('/api/erp/inventory/add', methods=['POST'])
def api_inventory_add():
    data = request.json
    return jsonify({'success': True, 'message': 'Inventory item added successfully'})
