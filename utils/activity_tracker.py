import sqlite3
from datetime import datetime
from database.models import execute_db, query_db
from utils.xp_engine import add_xp, log_activity, recalculate_analytics_snapshot, track_login_streak

_socketio = None

def set_socketio_instance(socketio):
    """
    Sets the global Socket.IO instance for real-time event broadcasting.
    """
    global _socketio
    _socketio = socketio

def emit_dashboard_update(user_id):
    """
    Emits real-time dashboard_update websocket events to the student's room,
    and updates global monitor rooms for teachers, parents, and admins.
    """
    global _socketio
    if _socketio:
        try:
            # Broadcast to private user room
            _socketio.emit('dashboard_update', {'user_id': user_id}, room=f'user_{user_id}')
            
            # Broadcast to global channels
            _socketio.emit('teacher_update', {'student_id': user_id})
            _socketio.emit('parent_update', {'student_id': user_id})
            _socketio.emit('admin_update', {'student_id': user_id})
        except Exception as e:
            print("[WebSocket Engine] Broadcasting update failed:", e)

def track_event(user_id, event_type, details="", metadata=None):
    """
    Central event tracking function. Maps actions to XP rewards, recalculates module progress,
    unlocks subsequent lessons in the accounting curriculum sequence, and pushes real-time WebSocket signals.
    """
    # 1. Event rewards map
    event_rewards = {
        'module_opened': {'xp': 10, 'desc': 'Opened learning module'},
        'lesson_completed': {'xp': 30, 'desc': 'Completed lesson topic'},
        'practice_submitted': {'xp': 50, 'desc': 'Completed practice set'},
        'simulation_used': {'xp': 25, 'desc': 'Executed business simulation action'},
        'ai_tutor_opened': {'xp': 15, 'desc': 'Consulted AI tutor'},
        'assignment_completed': {'xp': 150, 'desc': 'Completed class assignment'},
        'exam_attempted': {'xp': 100, 'desc': 'Attempted practical engine exam'},
        'gst_calculator_used': {'xp': 15, 'desc': 'Used GST taxation center'},
        'ledger_balanced': {'xp': 40, 'desc': 'Balanced a ledger T-account'},
        'trial_balance_tallied': {'xp': 50, 'desc': 'Tallied a Trial Balance statement'},
        'final_account_builder_completed': {'xp': 80, 'desc': 'Completed final accounts statements'}
    }
    
    reward = event_rewards.get(event_type, {'xp': 5, 'desc': 'Performed educational activity'})
    xp_gained = reward['xp']
    reason = details or reward['desc']
    
    # 2. Award XP
    add_xp(user_id, xp_gained, reason)
    
    # 3. Log Activity footprint
    log_activity(user_id, event_type, reason)
    
    # 4. Check for practice submission metadata
    if event_type == 'practice_submitted' and metadata:
        module_key = metadata.get('module_key')
        correct = metadata.get('correct_answers', 0)
        total = metadata.get('total_questions', 0)
        
        # Save practice session log
        execute_db(
            'INSERT INTO student_practice_sessions (student_id, module_key, correct_answers, total_questions) VALUES (?, ?, ?, ?)',
            (user_id, module_key, correct, total)
        )
        
        score = int((correct / total) * 100) if total > 0 else 0
        status = 'mastered' if score >= 80 else 'in_progress'
        
        try:
            execute_db(
                'INSERT INTO student_module_progress (student_id, module_key, status, mastery_percentage) VALUES (?, ?, ?, ?)',
                (user_id, module_key, status, score)
            )
        except sqlite3.IntegrityError:
            execute_db(
                '''UPDATE student_module_progress 
                   SET status = ?, mastery_percentage = MAX(mastery_percentage, ?), last_updated = CURRENT_TIMESTAMP 
                   WHERE student_id = ? AND module_key = ?''',
                (status, score, user_id, module_key)
            )
            
        # Curriculum locking/unlocking chain
        chain = ['journal', 'ledger', 'gst', 'trial_balance', 'final_accounts']
        if module_key in chain:
            idx = chain.index(module_key)
            if idx + 1 < len(chain) and status == 'mastered':
                next_mod = chain[idx + 1]
                execute_db(
                    "INSERT OR IGNORE INTO student_module_progress (student_id, module_key, status, mastery_percentage) VALUES (?, ?, 'in_progress', 0)",
                    (user_id, next_mod)
                )
                log_activity(user_id, 'module_unlocked', f'Unlocked subsequent module: {next_mod.capitalize()}')
                add_xp(user_id, 100, f'Curriculum Milestone: Unlocked {next_mod.capitalize()}!')
                
    # 5. Track daily streaks
    track_login_streak(user_id)
    
    # 6. Recalculate average accuracy & practice times
    recalculate_analytics_snapshot(user_id)
    
    # 7. Broadcast real-time signals
    emit_dashboard_update(user_id)
    
    return xp_gained
