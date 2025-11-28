from datetime import datetime


def get_today_iso() -> str:
    """Returns current date in YYYY-MM-DD format"""
    return datetime.now().strftime("%Y-%m-%d")


def get_current_timestamp() -> float:
    """Returns current timestamp"""
    return datetime.now().timestamp()