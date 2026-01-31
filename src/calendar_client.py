"""
Google Calendar API Client Module

This module handles all Calendar API interactions:
- Creating calendar events
- Checking for duplicate events
- Formatting event data

API Reference: https://developers.google.com/calendar/api/v3/reference
"""

from datetime import datetime, timedelta
from typing import Optional

from googleapiclient.discovery import Resource

from .models import MeetingDetails
from .utils.validators import to_rfc3339, get_end_time


def check_duplicate_event(
    service: Resource,
    title: str,
    start_time: datetime,
    calendar_id: str = "primary"
) -> bool:
    """
    Check if a similar event already exists to prevent duplicates.

    Args:
        service: Calendar API service resource
        title: Event title to check
        start_time: Event start time
        calendar_id: Calendar to check (default: primary)

    Returns:
        True if duplicate exists, False otherwise
    """
    try:
        # Search within 1 hour window around start time
        time_min = (start_time - timedelta(hours=1)).isoformat() + "Z"
        time_max = (start_time + timedelta(hours=1)).isoformat() + "Z"

        events_result = service.events().list(
            calendarId=calendar_id,
            timeMin=time_min,
            timeMax=time_max,
            singleEvents=True,
            q=title[:50]  # Search by first 50 chars of title
        ).execute()

        events = events_result.get("items", [])

        for event in events:
            if event.get("summary", "").lower() == title.lower():
                return True

        return False

    except Exception as e:
        print(f"Error checking for duplicate event: {e}")
        return False


def create_calendar_event(
    service: Resource,
    meeting: MeetingDetails,
    calendar_id: str = "primary"
) -> Optional[str]:
    """
    Create a calendar event from meeting details.

    Args:
        service: Calendar API service resource
        meeting: MeetingDetails object with event information
        calendar_id: Target calendar (default: primary)

    Returns:
        Event ID if created successfully, None otherwise
    """
    try:
        # Check for duplicates first
        if check_duplicate_event(service, meeting.title, meeting.start_datetime, calendar_id):
            print(f"Duplicate event found for: {meeting.title}")
            return None

        # Calculate end time
        end_time = get_end_time(meeting.start_datetime, meeting.duration_minutes)

        # Build event body
        event = {
            "summary": meeting.title,
            "start": {
                "dateTime": to_rfc3339(meeting.start_datetime),
                "timeZone": meeting.timezone,
            },
            "end": {
                "dateTime": to_rfc3339(end_time),
                "timeZone": meeting.timezone,
            },
        }

        # Add optional fields
        if meeting.location:
            event["location"] = meeting.location

        if meeting.notes:
            event["description"] = meeting.notes

        if meeting.attendees:
            event["attendees"] = [
                {"email": email} for email in meeting.attendees
            ]

        # Create the event
        created_event = service.events().insert(
            calendarId=calendar_id,
            body=event
        ).execute()

        return created_event.get("id")

    except Exception as e:
        print(f"Error creating calendar event: {e}")
        return None
