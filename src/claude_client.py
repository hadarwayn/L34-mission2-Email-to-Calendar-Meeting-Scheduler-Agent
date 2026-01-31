"""
Claude AI Client Module

This module handles all Claude API interactions:
- Analyzing emails to detect meeting requests
- Extracting structured meeting details
- Generating professional reply drafts

Uses Claude 3 Haiku for fast, cost-effective processing.
"""

import json
import os
from typing import Optional

import anthropic
from dotenv import load_dotenv

from .models import MeetingAnalysis
from .utils.config import get_env_path


# Meeting analysis prompt template
MEETING_ANALYSIS_PROMPT = """Analyze this email and determine if it's a meeting request.
If it is a meeting request, extract the meeting details.

Email Subject: {subject}

Email Body:
{body}

Respond with a JSON object in this exact format:
{{
    "is_meeting_request": true/false,
    "confidence": 0.0 to 1.0,
    "meeting_details": {{
        "title": "Meeting title or subject",
        "date": "YYYY-MM-DD",
        "time": "HH:MM",
        "duration_minutes": 60,
        "attendees": ["email1@example.com"],
        "location": "Location or empty string",
        "notes": "Any additional notes or empty string"
    }}
}}

If not a meeting request, set is_meeting_request to false and meeting_details to null.
Use today's date context if dates are relative (like "tomorrow" or "next Tuesday").
Today's date is provided in the system context."""


def get_claude_client() -> anthropic.Anthropic:
    """
    Create and return an Anthropic client.

    Returns:
        Configured Anthropic client

    Raises:
        ValueError: If API key is not found
    """
    env_path = get_env_path()
    if env_path.exists():
        load_dotenv(env_path)

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY not found.\n"
            "Please add it to secrets/.env file."
        )

    return anthropic.Anthropic(api_key=api_key)


def analyze_email(
    client: anthropic.Anthropic,
    subject: str,
    body: str,
    confidence_threshold: float = 0.7,
    model: str = "claude-3-haiku-20240307"
) -> Optional[MeetingAnalysis]:
    """
    Analyze an email to detect and extract meeting details.

    Args:
        client: Anthropic client
        subject: Email subject
        body: Email body text
        confidence_threshold: Minimum confidence to accept result

    Returns:
        MeetingAnalysis if meeting detected above threshold, None otherwise
    """
    try:
        from datetime import datetime
        today = datetime.now().strftime("%Y-%m-%d")

        prompt = MEETING_ANALYSIS_PROMPT.format(subject=subject, body=body)

        message = client.messages.create(
            model=model,
            max_tokens=1024,
            system=f"You are an email analysis assistant. Today's date is {today}. "
                   "Respond only with valid JSON.",
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse response
        response_text = message.content[0].text
        result = json.loads(response_text)

        # Check confidence threshold
        if not result.get("is_meeting_request", False):
            return None

        if result.get("confidence", 0) < confidence_threshold:
            return None

        return MeetingAnalysis(
            is_meeting_request=result["is_meeting_request"],
            confidence=result["confidence"],
            meeting_details=result.get("meeting_details")
        )

    except Exception as e:
        print(f"Error analyzing email: {e}")
        return None


def generate_reply_draft(
    client: anthropic.Anthropic,
    meeting_details: dict,
    sender_name: str,
    model: str = "claude-3-haiku-20240307"
) -> str:
    """
    Generate a professional reply confirming meeting details.

    Args:
        client: Anthropic client
        meeting_details: Dictionary of meeting information
        sender_name: Name of the email sender

    Returns:
        Generated reply text
    """
    try:
        prompt = f"""Generate a brief, professional email reply confirming a meeting.

Meeting Details:
- Title: {meeting_details.get('title', 'Meeting')}
- Date: {meeting_details.get('date', '')}
- Time: {meeting_details.get('time', '')}
- Duration: {meeting_details.get('duration_minutes', 60)} minutes
- Location: {meeting_details.get('location', 'TBD')}

Sender's name: {sender_name}

Write a friendly, professional confirmation. Keep it brief (3-5 sentences).
Start with a greeting and end with a sign-off. Do not include subject line."""

        message = client.messages.create(
            model=model,
            max_tokens=512,
            messages=[{"role": "user", "content": prompt}]
        )

        return message.content[0].text

    except Exception as e:
        print(f"Error generating reply: {e}")
        return _fallback_reply(meeting_details, sender_name)


def _fallback_reply(meeting_details: dict, sender_name: str) -> str:
    """Generate a simple fallback reply if AI fails."""
    return (
        f"Hi {sender_name},\n\n"
        f"Thank you for the meeting request. I've added this to my calendar:\n\n"
        f"- {meeting_details.get('title', 'Meeting')}\n"
        f"- {meeting_details.get('date', '')} at {meeting_details.get('time', '')}\n\n"
        f"Looking forward to it!\n\n"
        f"Best regards"
    )
