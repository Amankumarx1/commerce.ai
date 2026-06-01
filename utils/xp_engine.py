import sqlite3
from datetime import datetime, date, timedelta
from database.models import get_db, query_db, execute_db

def init_analytics_db():
    """
    Ensures all Phase 4 educational intelligence analytics tables are initialized in SQLite.
    """
    db = get_db()
    # 1. student_xp_logs
    db.execute('''
        CREATE TABLE IF NOT EXISTS student_xp_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            xp_amount INTEGER NOT NULL,
            reason TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 2. student_module_progress
    db.execute('''
        CREATE TABLE IF NOT EXISTS student_module_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            module_key TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'locked', -- locked, in_progress, completed, mastered
            mastery_percentage INTEGER DEFAULT 0,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(student_id, module_key)
        )
    ''')
    # 3. student_activity_logs
    db.execute('''
        CREATE TABLE IF NOT EXISTS student_activity_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            activity_type TEXT NOT NULL, -- login, module_open, practice_attempt, simulation_action, ai_tutor, etc.
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 4. student_streaks
    db.execute('''
        CREATE TABLE IF NOT EXISTS student_streaks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER UNIQUE NOT NULL,
            consecutive_days INTEGER DEFAULT 0,
            last_active_date TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 5. student_analytics_snapshots
    db.execute('''
        CREATE TABLE IF NOT EXISTS student_analytics_snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER UNIQUE NOT NULL,
            accuracy REAL DEFAULT 0.0,
            practice_time_hrs REAL DEFAULT 0.0,
            weak_areas TEXT, -- JSON string or comma-separated
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 6. student_practice_sessions
    db.execute('''
        CREATE TABLE IF NOT EXISTS student_practice_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            module_key TEXT NOT NULL,
            duration_seconds INTEGER DEFAULT 0,
            correct_answers INTEGER DEFAULT 0,
            total_questions INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 7. teacher_analytics
    db.execute('''
        CREATE TABLE IF NOT EXISTS teacher_analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_id INTEGER NOT NULL,
            class_id INTEGER NOT NULL,
            insight_summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 8. parent_activity_logs
    db.execute('''
        CREATE TABLE IF NOT EXISTS parent_activity_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parent_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            action_taken TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 9. admin_system_reports
    db.execute('''
        CREATE TABLE IF NOT EXISTS admin_system_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            admin_id INTEGER NOT NULL,
            report_type TEXT NOT NULL,
            summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 10. xp_history
    db.execute('''
        CREATE TABLE IF NOT EXISTS xp_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            total_xp INTEGER DEFAULT 0,
            date_recorded TEXT NOT NULL,
            UNIQUE(student_id, date_recorded)
        )
    ''')
    db.commit()


# ==========================================
# XP LOGIC ENGINE
# ==========================================
def add_xp(student_id, xp_amount, reason):
    """
    Awards XP to a student, registers logs in student_xp_logs, 
    and updates cumulative history in xp_history.
    """
    init_analytics_db()
    # Log XP details
    execute_db(
        'INSERT INTO student_xp_logs (student_id, xp_amount, reason) VALUES (?, ?, ?)',
        (student_id, xp_amount, reason)
    )

    # Calculate current day cumulative XP
    today_str = date.today().isoformat()
    
    # Get total XP awarded so far
    total_row = query_db('SELECT SUM(xp_amount) as total FROM student_xp_logs WHERE student_id = ?', (student_id,), one=True)
    total_xp = total_row['total'] if total_row and total_row['total'] else 0

    # Insert or update today's cumulative value in xp_history
    try:
        execute_db(
            'INSERT INTO xp_history (student_id, total_xp, date_recorded) VALUES (?, ?, ?)',
            (student_id, total_xp, today_str)
        )
    except sqlite3.IntegrityError:
        execute_db(
            'UPDATE xp_history SET total_xp = ? WHERE student_id = ? AND date_recorded = ?',
            (total_xp, student_id, today_str)
        )

    # Log to student_activity_logs
    log_activity(student_id, 'xp_gain', f"Earned +{xp_amount} XP for: {reason}")
    return total_xp


def log_activity(student_id, activity_type, description):
    """
    Logs student actions to student_activity_logs.
    """
    init_analytics_db()
    execute_db(
        'INSERT INTO student_activity_logs (student_id, activity_type, description) VALUES (?, ?, ?)',
        (student_id, activity_type, description)
    )


# ==========================================
# STREAK TRACKER ENGINE
# ==========================================
def track_login_streak(student_id):
    """
    Verifies and maintains daily learning streaks.
    """
    init_analytics_db()
    today_str = date.today().isoformat()
    yesterday_str = (date.today() - timedelta(days=1)).isoformat()

    streak = query_db('SELECT * FROM student_streaks WHERE student_id = ?', (student_id,), one=True)
    
    if not streak:
        # Create initial streak
        execute_db(
            'INSERT INTO student_streaks (student_id, consecutive_days, last_active_date) VALUES (?, 1, ?)',
            (student_id, today_str)
        )
        add_xp(student_id, 10, "First Day Streak initiated")
        return 1

    last_active = streak['last_active_date']
    current_days = streak['consecutive_days']

    if last_active == today_str:
        # Already checked today
        return current_days
    elif last_active == yesterday_str:
        # Streak continues!
        new_days = current_days + 1
        execute_db(
            'UPDATE student_streaks SET consecutive_days = ?, last_active_date = ? WHERE student_id = ?',
            (new_days, today_str, student_id)
        )
        
        # Award special bonuses
        if new_days % 5 == 0:
            add_xp(student_id, 100, f"{new_days}-Day Streak Bonus! 🔥")
        else:
            add_xp(student_id, 20, f"Daily Streak continued: {new_days} Days")
        return new_days
    else:
        # Streak broke, reset to 1
        execute_db(
            'UPDATE student_streaks SET consecutive_days = 1, last_active_date = ? WHERE student_id = ?',
            (today_str, student_id)
        )
        add_xp(student_id, 10, "Streak reset - Daily target started")
        return 1


# ==========================================
# PRACTICE SESSION & ACCURACY TRACKER
# ==========================================
def record_practice_session(student_id, module_key, duration_seconds, correct_answers, total_questions):
    """
    Records a completed practice/quiz session. Recalculates average accuracy, 
    mastery, and updates module progress.
    """
    init_analytics_db()
    # 1. Log practice session
    execute_db(
        '''INSERT INTO student_practice_sessions 
           (student_id, module_key, duration_seconds, correct_answers, total_questions) 
           VALUES (?, ?, ?, ?, ?)''',
        (student_id, module_key, duration_seconds, correct_answers, total_questions)
    )

    # 2. Award XP
    accuracy = (correct_answers / total_questions * 100) if total_questions > 0 else 0
    base_xp = 25
    accuracy_bonus = 25 if accuracy == 100 else 0
    total_earned = int(base_xp + accuracy_bonus)
    add_xp(student_id, total_earned, f"Practice completed in {module_key.capitalize()} ({int(accuracy)}% accuracy)")

    # 3. Recalculate student analytics snapshot
    recalculate_analytics_snapshot(student_id)

    # 4. Update module progress
    update_module_progress(student_id, module_key, accuracy)


def recalculate_analytics_snapshot(student_id):
    """
    Re-aggregates total practice time, average accuracy, and updates snapshots.
    """
    init_analytics_db()
    sessions = query_db('SELECT * FROM student_practice_sessions WHERE student_id = ?', (student_id,))
    if not sessions:
        return

    total_correct = sum(s['correct_answers'] for s in sessions)
    total_q = sum(s['total_questions'] for s in sessions)
    avg_accuracy = (total_correct / total_q * 100) if total_q > 0 else 0.0
    
    total_sec = sum(s['duration_seconds'] for s in sessions)
    practice_hrs = round(total_sec / 3600.0, 2)

    # Find weak areas (topics with average accuracy < 75%)
    topic_accuracy = {}
    for s in sessions:
        t = s['module_key']
        if t not in topic_accuracy:
            topic_accuracy[t] = []
        topic_accuracy[t].append(s['correct_answers'] / s['total_questions'] if s['total_questions'] > 0 else 0)

    weak_areas = []
    for t, accs in topic_accuracy.items():
        avg = sum(accs) / len(accs) * 100
        if avg < 75:
            weak_areas.append(t.capitalize())
    
    weak_areas_str = ", ".join(weak_areas)

    try:
        execute_db(
            '''INSERT INTO student_analytics_snapshots (student_id, accuracy, practice_time_hrs, weak_areas) 
               VALUES (?, ?, ?, ?)''',
            (student_id, avg_accuracy, practice_hrs, weak_areas_str)
        )
    except sqlite3.IntegrityError:
        execute_db(
            '''UPDATE student_analytics_snapshots 
               SET accuracy = ?, practice_time_hrs = ?, weak_areas = ?, last_updated = CURRENT_TIMESTAMP 
               WHERE student_id = ?''',
            (avg_accuracy, practice_hrs, weak_areas_str, student_id)
        )


def update_module_progress(student_id, module_key, accuracy):
    """
    Sets module status dynamically: locked, in_progress, completed, mastered.
    """
    init_analytics_db()
    # Check current status
    prog = query_db('SELECT * FROM student_module_progress WHERE student_id = ? AND module_key = ?', (student_id, module_key), one=True)
    
    mastery = int(accuracy)
    status = 'in_progress'
    if accuracy >= 90:
        status = 'mastered'
    elif accuracy >= 60:
        status = 'completed'

    if not prog:
        execute_db(
            '''INSERT INTO student_module_progress (student_id, module_key, status, mastery_percentage) 
               VALUES (?, ?, ?, ?)''',
            (student_id, module_key, status, mastery)
        )
    else:
        # Keep highest status and mastery
        new_mastery = max(prog['mastery_percentage'], mastery)
        new_status = prog['status']
        status_rank = {'locked': 0, 'in_progress': 1, 'completed': 2, 'mastered': 3}
        if status_rank[status] > status_rank[prog['status']]:
            new_status = status

        execute_db(
            '''UPDATE student_module_progress 
               SET status = ?, mastery_percentage = ?, last_updated = CURRENT_TIMESTAMP 
               WHERE student_id = ? AND module_key = ?''',
            (new_status, new_mastery, student_id, module_key)
        )

    # Auto-unlock next logic
    unlock_chain = ['journal', 'ledger', 'gst', 'trial_balance', 'final_accounts']
    if module_key in unlock_chain and accuracy >= 60:
        idx = unlock_chain.index(module_key)
        if idx + 1 < len(unlock_chain):
            next_mod = unlock_chain[idx + 1]
            # Ensure next is unlocked/in_progress instead of locked
            next_prog = query_db('SELECT * FROM student_module_progress WHERE student_id = ? AND module_key = ?', (student_id, next_mod), one=True)
            if not next_prog:
                execute_db(
                    '''INSERT INTO student_module_progress (student_id, module_key, status, mastery_percentage) 
                       VALUES (?, ?, 'in_progress', 0)''',
                    (student_id, next_mod)
                )
