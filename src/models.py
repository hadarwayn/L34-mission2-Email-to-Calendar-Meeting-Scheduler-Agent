"""
Data Models Module

This module contains all data classes used across the application.
Centralized here to avoid circular imports.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional, Dict, Any


@dataclass
class EmailContent:
    """
    Represents an email's content for processing.

    Attributes:
        message_id: Unique Gmail message ID
        thread_id: Gmail thread ID for reply threading
        subject: Email subject line
        body: Plain text email body
        sender: Sender's email address (may include name)
    """
    message_id: str
    thread_id: str
    subject: str
    body: str
    sender: str

    def get_sender_name(self) -> str:
        """Extract sender name from email address."""
        if "<" in self.sender:
            return self.sender.split("<")[0].strip().strip('"')
        return self.sender.split("@")[0]

    def get_sender_email(self) -> str:
        """Extract clean email address from sender."""
        if "<" in self.sender:
            return self.sender.split("<")[1].rstrip(">")
        return self.sender


@dataclass
class MeetingDetails:
    """
    Structured meeting information for calendar event creation.

    Attributes:
        title: Meeting title/subject
        start_datetime: Meeting start time
        duration_minutes: Meeting length in minutes
        timezone: Timezone for the event
        attendees: List of attendee email addresses
        location: Physical or virtual meeting location
        notes: Additional meeting notes
    """
    title: str
    start_datetime: datetime
    duration_minutes: int = 60
    timezone: str = "UTC"
    attendees: List[str] = field(default_factory=list)
    location: str = ""
    notes: str = ""


@dataclass
class MeetingAnalysis:
    """
    Result of AI email analysis.

    Attributes:
        is_meeting_request: Whether email is a meeting request
        confidence: AI confidence score (0-1)
        meeting_details: Raw meeting details dict if detected
    """
    is_meeting_request: bool
    confidence: float
    meeting_details: Optional[Dict[str, Any]] = None


@dataclass
class ProcessingResult:
    """Result of processing a single email."""
    success: bool
    is_meeting: bool
    calendar_event_id: Optional[str] = None
    draft_id: Optional[str] = None
    error: Optional[str] = None
