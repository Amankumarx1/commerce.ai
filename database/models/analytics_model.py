from database.connection import query_db, execute_db

def get_student_progress(student_id):
    return query_db('SELECT * FROM student_progress WHERE student_id = ? ORDER BY completed_at DESC', (student_id,))

def record_progress(student_id, module_name, score):
    return execute_db(
        'INSERT INTO student_progress (student_id, module_name, score) VALUES (?, ?, ?)',
        (student_id, module_name, score)
    )

def get_class_analytics(class_id):
    return query_db('SELECT * FROM student_progress sp JOIN student_classes sc ON sp.student_id = sc.student_id WHERE sc.class_id = ?', (class_id,))
