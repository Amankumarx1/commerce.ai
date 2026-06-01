def format_percentage(value):
    """Format value as percentage string."""
    return f"{value:.1f}%"

def format_date_str(date_obj):
    """Format date object into standard DD-MMM-YYYY."""
    return date_obj.strftime("%d-%b-%Y") if date_obj else ""
