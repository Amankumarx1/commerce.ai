from functools import wraps
from flask import session, redirect, url_for, flash, jsonify, request

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            if request.path.startswith('/api/'):
                return jsonify({'success': False, 'message': 'Authentication required'}), 401
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth_login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if session.get('user_role') != role and session.get('user_role') != 'admin':
                if request.path.startswith('/api/'):
                    return jsonify({'success': False, 'message': 'Unauthorized access'}), 403
                flash('You do not have permission to access this resource.', 'danger')
                return redirect(url_for('dashboard_student'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator
