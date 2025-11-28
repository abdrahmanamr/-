import math
import logging
from datetime import datetime


def custom_round(amount: float) -> int:
    """
    Round up to nearest 10 if > 100, else standard round.
    For > 100, decimals are floored before rounding up to nearest 10.
    """
    try:
        if amount > 100:
            floored_amount = math.floor(amount)
            return math.ceil(floored_amount / 10) * 10
        return round(amount)
    except Exception as e:
        logging.exception(f"Error in custom_round: {e}")
        return 0


def calculate_daily_prorated(amount: float, period: str) -> float:
    """
    Calculate daily cost based on 28-day month logic.
    """
    try:
        period = str(period).lower()
        if period == "daily":
            return amount
        elif period == "weekly":
            return amount / 7.0
        elif period == "monthly":
            return amount / 28.0
        elif period == "yearly":
            return amount / 336.0
        return 0.0
    except Exception as e:
        logging.exception(f"Error in calculate_daily_prorated: {e}")
        return 0.0


def calculate_daily_by_due_date(
    target_amount: float, current_balance: float, due_date_str: str
) -> float:
    """
    Calculate daily amount needed to reach target by due date.
    """
    try:
        if not due_date_str:
            return 0.0
        due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
        today = datetime.now()
        due_date = due_date.replace(hour=0, minute=0, second=0, microsecond=0)
        today = today.replace(hour=0, minute=0, second=0, microsecond=0)
        delta = due_date - today
        days_remaining = delta.days
        remaining_amount = target_amount - current_balance
        if remaining_amount <= 0:
            return 0.0
        if days_remaining <= 0:
            return remaining_amount
        return remaining_amount / days_remaining
    except ValueError as e:
        logging.exception(f"ValueError in calculate_daily_by_due_date: {e}")
        return 0.0
    except Exception as e:
        logging.exception(f"Error in calculate_daily_by_due_date: {e}")
        return 0.0