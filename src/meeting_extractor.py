"""
Meeting Extractor Module

This module handles the extraction and validation of meeting details
from AI analysis results. It provides:
- Data classes for meeting information
- Validation of meeting data
- Conversion from AI output to structured objects

The module ensures all meeting data is properly formatted
for calendar event creation.
"""

from datetime import datetime
from typing import List, Dict, Any

from .models import MeetingDetails
from .utils.validators import parse_datetime


def create_meeting_from_analysis(
    details: Dict[str, Any],
    default_timezone: str = "UTC",
    default_duration_minutes: int = 60
) -> MeetingDetails:
    """
    Create a MeetingDetails object from AI analysis output.

    Args:
        details: Dictionary from AI analysis with meeting info
        default_timezone: Fallback timezone if not specified
        default_duration_minutes: Fallback duration if not specified

    Returns:
        Validated MeetingDetails object
    """
    # Extract and validate datetime
    date_str = details.get("date", "")
    time_str = details.get("time", "")
    start_dt = parse_datetime(date_str, time_str)

    # Extract attendees (ensure list format)
    attendees = details.get("attendees", [])
    if isinstance(attendees, str):
        attendees = [a.strip() for a in attendees.split(",")]

    return MeetingDetails(
        title=details.get("title", "Meeting"),
        start_datetime=start_dt,
        duration_minutes=int(details.get("duration_minutes", default_duration_minutes)),
        timezone=details.get("timezone", default_timezone),
        attendees=attendees,
        location=details.get("location", ""),
        notes=details.get("notes", "")
    )


def validate_meeting_details(meeting: MeetingDetails) -> List[str]:
    """
    Validate meeting details and return any issues.

    Args:
        meeting: MeetingDetails to validate

    Returns:
        List of validation error messages (empty if valid)
    """
    errors = []

    if not meeting.title:
        errors.append("Meeting title is required")

    if meeting.duration_minutes < 5:
        errors.append("Meeting duration must be at least 5 minutes")

    if meeting.duration_minutes > 480:
        errors.append("Meeting duration cannot exceed 8 hours")

    if meeting.start_datetime < datetime.now():
        errors.append("Meeting start time is in the past")

    return errors
