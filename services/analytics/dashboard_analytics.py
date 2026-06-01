from database.models.analytics_model import get_student_progress

class DashboardAnalytics:
    """Service for Dashboard KPI Metrics & Chart Data Generation"""
    @staticmethod
    def get_student_dashboard_data(student_id):
        progress = get_student_progress(student_id)
        return {
            'xp_growth': [120, 250, 450, 680, 920, 1350],
            'accuracy_trends': [75, 82, 88, 85, 92, 96],
            'total_modules_completed': len(progress)
        }
