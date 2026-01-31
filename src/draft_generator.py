"""
Draft Generator Module

This module generates professional email draft replies
for meeting confirmations. Features:
- Professional, friendly tone
- Meeting details summary
- Customizable greetings

Draft replies are saved to Gmail Drafts folder for
human review before sending.
"""

from .models import MeetingDetails


def format_confirmation_email(meeting: MeetingDetails, sender_name: str) -> str:
    """
    Format a professional meeting confirmation email.

    Args:
        meeting: MeetingDetails object with meeting info
        sender_name: Name of the person who sent the request

    Returns:
        Formatted email body text
    """
    greeting = get_greeting(sender_name)
    date_str = meeting.start_datetime.strftime("%A, %B %d, %Y")
    time_str = meeting.start_datetime.strftime("%I:%M %p")

    # Build meeting summary
    summary_lines = [
        f"Title: {meeting.title}",
        f"Date: {date_str}",
        f"Time: {time_str}",
        f"Duration: {meeting.duration_minutes} minutes",
    ]

    if meeting.location:
        summary_lines.append(f"Location: {meeting.location}")

    meeting_summary = "\n".join(f"  - {line}" for line in summary_lines)

    # Compose email
    email_body = f"""{greeting}

Thank you for the meeting request. I've added it to my calendar.

Meeting Details:
{meeting_summary}

Looking forward to our discussion!

Best regards"""

    return email_body


def get_greeting(sender_name: str) -> str:
    """
    Generate an appropriate greeting based on sender name.

    Args:
        sender_name: Name of the email sender

    Returns:
        Greeting string
    """
    # Clean up the name
    name = sender_name.strip()

    # Extract first name if full name provided
    if " " in name:
        name = name.split()[0]

    # Capitalize properly
    name = name.title()

    if name:
        return f"Hi {name},"
    else:
        return "Hello,"


def format_decline_email(meeting: MeetingDetails, sender_name: str) -> str:
    """
    Format a polite meeting decline email (for future use).

    Args:
        meeting: MeetingDetails object with meeting info
        sender_name: Name of the person who sent the request

    Returns:
        Formatted decline email body
    """
    greeting = get_greeting(sender_name)
    date_str = meeting.start_datetime.strftime("%A, %B %d, %Y")

    return f"""{greeting}

Thank you for the meeting invitation for {meeting.title} on {date_str}.

Unfortunately, I have a conflict at that time and won't be able to attend.

Would it be possible to reschedule? I'm happy to suggest some alternative times that work better for me.

Best regards"""
