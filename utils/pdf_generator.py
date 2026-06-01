class PDFGenerator:
    """Utility for generating verifiable PDF Certificates & Financial Reports"""
    @staticmethod
    def generate_certificate(student_name, course_name):
        # Simulated PDF generation or HTML template rendering
        return f"Certificate generated for {student_name} - {course_name}"

    @staticmethod
    def generate_financial_report(user_id, report_type='Balance Sheet'):
        return f"Financial Report ({report_type}) generated for User {user_id}"
