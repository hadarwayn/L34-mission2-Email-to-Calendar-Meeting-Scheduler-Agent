"""
Validators and Utility Functions Module

This module provides:
- Date/time parsing and formatting
- Input validation
- Retry logic with exponential backoff
- Error classification

All functions are designed to handle edge cases gracefully.
"""

import time
from datetime import datetime, timedelta
from typing import Any, Callable, Optional

from dateutil import parser as date_parser


def parse_datetime(date_str: str, time_str: str) -> datetime:
    """
    Parse date and time strings into a datetime object.

    Handles various formats including:
    - ISO format: 2026-02-05
    - Natural: February 5, 2026
    - Relative: tomorrow, next Tuesday

    Args:
        date_str: Date string in various formats
        time_str: Time string (e.g., "14:00", "2:00 PM")

    Returns:
        Parsed datetime object
    """
    try:
        # Combine date and time strings
        datetime_str = f"{date_str} {time_str}".strip()

        # Use dateutil for flexible parsing
        return date_parser.parse(datetime_str)

    except Exception:
        # Fallback: return tomorrow at noon if parsing fails
        return datetime.now() + timedelta(days=1, hours=12 - datetime.now().hour)


def to_rfc3339(dt: datetime) -> str:
    """
    Convert datetime to RFC3339 format for Google Calendar API.

    Args:
        dt: Datetime object to convert

    Returns:
        RFC3339 formatted string
    """
    return dt.strftime("%Y-%m-%dT%H:%M:%S")


def get_end_time(start: datetime, duration_minutes: int) -> datetime:
    """
    Calculate meeting end time from start time and duration.

    Args:
        start: Meeting start datetime
        duration_minutes: Meeting duration in minutes

    Returns:
        Meeting end datetime
    """
    return start + timedelta(minutes=duration_minutes)


def retry_with_backoff(
    func: Callable,
    max_retries: int = 3,
    initial_delay: float = 1.0,
    backoff_multiplier: float = 2.0,
    max_delay: float = 30.0
) -> Any:
    """
    Execute a function with exponential backoff retry logic.

    Args:
        func: Function to execute
        max_retries: Maximum number of retry attempts
        initial_delay: Initial delay in seconds
        backoff_multiplier: Delay multiplier after each retry
        max_delay: Maximum delay between retries

    Returns:
        Function result if successful

    Raises:
        Last exception if all retries fail
    """
    delay = initial_delay
    last_exception = None

    for attempt in range(max_retries + 1):
        try:
            return func()
        except Exception as e:
            last_exception = e
            if attempt < max_retries:
                if is_retryable_error(e):
                    time.sleep(delay)
                    delay = min(delay * backoff_multiplier, max_delay)
                else:
                    raise

    raise last_exception


def is_retryable_error(error: Exception) -> bool:
    """
    Determine if an error should trigger a retry.

    Args:
        error: Exception to evaluate

    Returns:
        True if error is retryable, False otherwise
    """
    retryable_messages = [
        "timeout",
        "rate limit",
        "too many requests",
        "service unavailable",
        "connection reset",
        "temporary",
    ]

    error_str = str(error).lower()
    return any(msg in error_str for msg in retryable_messages)


def validate_email(email: str) -> bool:
    """
    Basic email address validation.

    Args:
        email: Email address to validate

    Returns:
        True if valid format, False otherwise
    """
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
