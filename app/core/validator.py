"""
Input validation functions for the Sleep Tracker application.
"""
from datetime import datetime


def validate_date(date_str):
    """
    Validate date string in YYYY-MM-DD format.

    Args:
        date_str (str): Date string to validate

    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if not date_str or not date_str.strip():
        return False, "Date cannot be empty"

    try:
        datetime.strptime(date_str.strip(), "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Invalid date format. Use YYYY-MM-DD (e.g., 2025-10-09)"


def validate_time(time_str):
    """
    Validate time string in various formats.

    Args:
        time_str (str): Time string to validate

    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if not time_str or not time_str.strip():
        return False, "Time cannot be empty"

    valid_formats = ["%I:%M %p", "%H:%M", "%I:%M%p"]

    for fmt in valid_formats:
        try:
            datetime.strptime(time_str.strip(), fmt)
            return True, ""
        except ValueError:
            continue

    return False, "Invalid time format. Use HH:MM AM/PM (e.g., 10:30 PM)"


def validate_quality(quality_value):
    """
    Validate sleep quality value.

    Args:
        quality_value (int): Quality value to validate

    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if not isinstance(quality_value, int):
        return False, "Quality must be a number"

    if quality_value < 1 or quality_value > 10:
        return False, "Quality must be between 1 and 10"

    return True, ""


def validate_sleep_entry(date_str, sleep_time, wake_time, quality):
    """
    Validate all fields for a sleep entry.

    Args:
        date_str (str): Date string
        sleep_time (str): Sleep time string
        wake_time (str): Wake time string
        quality (int): Quality value

    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    # Validate date
    is_valid, error = validate_date(date_str)
    if not is_valid:
        return False, error

    # Validate sleep time
    is_valid, error = validate_time(sleep_time)
    if not is_valid:
        return False, f"Sleep time error: {error}"

    # Validate wake time
    is_valid, error = validate_time(wake_time)
    if not is_valid:
        return False, f"Wake time error: {error}"

    # Validate quality
    is_valid, error = validate_quality(quality)
    if not is_valid:
        return False, error

    return True, ""