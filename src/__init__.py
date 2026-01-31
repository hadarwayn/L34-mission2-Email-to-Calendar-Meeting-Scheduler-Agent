"""
Email-to-Calendar Meeting Scheduler Agent - Source Package

This package contains all the core modules for the autonomous email agent:
- models: Data classes used across the application
- auth: Google OAuth 2.0 authentication
- gmail_client: Gmail API interactions
- calendar_client: Google Calendar API interactions
- claude_client: Claude AI integration
- email_processor: Email processing pipeline
- meeting_extractor: AI-based meeting detail extraction
- draft_generator: Professional reply generation
"""

from .models import EmailContent, MeetingDetails, MeetingAnalysis, ProcessingResult
from .auth import get_gmail_service, get_calendar_service, get_google_credentials
from .gmail_client import fetch_unread_emails, get_email_content, mark_as_read, create_draft
from .calendar_client import create_calendar_event, check_duplicate_event
from .claude_client import get_claude_client, analyze_email, generate_reply_draft
from .email_processor import process_single_email
from .meeting_extractor import create_meeting_from_analysis
from .draft_generator import format_confirmation_email

__all__ = [
    # Models
    "EmailContent",
    "MeetingDetails",
    "MeetingAnalysis",
    "ProcessingResult",
    # Auth
    "get_gmail_service",
    "get_calendar_service",
    "get_google_credentials",
    # Gmail
    "fetch_unread_emails",
    "get_email_content",
    "mark_as_read",
    "create_draft",
    # Calendar
    "create_calendar_event",
    "check_duplicate_event",
    # Claude
    "get_claude_client",
    "analyze_email",
    "generate_reply_draft",
    # Processing
    "process_single_email",
    "create_meeting_from_analysis",
    "format_confirmation_email",
]
