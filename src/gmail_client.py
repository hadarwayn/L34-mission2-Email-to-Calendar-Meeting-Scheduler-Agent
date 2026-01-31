"""
Gmail API Client Module

This module handles all Gmail API interactions:
- Fetching unread emails with time filtering
- Extracting email content (subject, body, sender)
- Creating draft replies
- Marking emails as read

API Reference: https://developers.google.com/gmail/api/reference/rest
"""

import base64
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from typing import List, Optional

from googleapiclient.discovery import Resource

from .models import EmailContent


def fetch_unread_emails(
    service: Resource,
    max_count: int = 10,
    max_age_days: float = 1.0,
    labels: Optional[List[str]] = None
) -> List[EmailContent]:
    """
    Fetch unread emails from Gmail inbox with time filtering.

    Args:
        service: Gmail API service resource
        max_count: Maximum number of emails to fetch (1-50)
        max_age_days: Only fetch emails from last N days (0.25-365)
        labels: Gmail labels to check (default: INBOX)

    Returns:
        List of EmailContent objects for unread emails
    """
    try:
        # Build query with time filter
        # Gmail uses "after:" with epoch timestamp
        cutoff_date = datetime.now() - timedelta(days=max_age_days)
        epoch_seconds = int(cutoff_date.timestamp())

        # Build query string
        query_parts = [
            "is:unread",
            f"after:{epoch_seconds}"
        ]

        # Add label filter if specified
        if labels:
            label_query = " OR ".join([f"in:{label}" for label in labels])
            query_parts.append(f"({label_query})")

        query = " ".join(query_parts)

        results = service.users().messages().list(
            userId="me",
            q=query,
            maxResults=max_count
        ).execute()

        messages = results.get("messages", [])
        emails = []

        for msg in messages:
            email_content = get_email_content(service, msg["id"])
            if email_content:
                emails.append(email_content)

        return emails

    except Exception as e:
        print(f"Error fetching emails: {e}")
        return []


def get_email_content(service: Resource, message_id: str) -> Optional[EmailContent]:
    """
    Extract content from a specific email.

    Args:
        service: Gmail API service resource
        message_id: Gmail message ID

    Returns:
        EmailContent object with email details, or None if error
    """
    try:
        message = service.users().messages().get(
            userId="me",
            id=message_id,
            format="full"
        ).execute()

        headers = message.get("payload", {}).get("headers", [])

        # Extract headers
        subject = ""
        sender = ""
        for header in headers:
            if header["name"].lower() == "subject":
                subject = header["value"]
            elif header["name"].lower() == "from":
                sender = header["value"]

        # Extract body
        body = _extract_body(message.get("payload", {}))
        thread_id = message.get("threadId", "")

        return EmailContent(
            message_id=message_id,
            thread_id=thread_id,
            subject=subject,
            body=body,
            sender=sender
        )

    except Exception as e:
        print(f"Error getting email content: {e}")
        return None


def _extract_body(payload: dict) -> str:
    """Extract plain text body from email payload."""
    body = ""

    if "body" in payload and payload["body"].get("data"):
        body = base64.urlsafe_b64decode(payload["body"]["data"]).decode("utf-8")
    elif "parts" in payload:
        for part in payload["parts"]:
            if part.get("mimeType") == "text/plain":
                if part.get("body", {}).get("data"):
                    body = base64.urlsafe_b64decode(
                        part["body"]["data"]
                    ).decode("utf-8")
                    break
            elif "parts" in part:
                body = _extract_body(part)
                if body:
                    break

    return body


def mark_as_read(service: Resource, message_id: str) -> bool:
    """
    Mark an email as read by removing UNREAD label.

    Args:
        service: Gmail API service resource
        message_id: Gmail message ID

    Returns:
        True if successful, False otherwise
    """
    try:
        service.users().messages().modify(
            userId="me",
            id=message_id,
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()
        return True
    except Exception as e:
        print(f"Error marking email as read: {e}")
        return False


def create_draft(
    service: Resource,
    to: str,
    subject: str,
    body: str,
    thread_id: str = ""
) -> Optional[str]:
    """
    Create a draft reply in Gmail.

    Args:
        service: Gmail API service resource
        to: Recipient email address
        subject: Email subject (will add Re: if not present)
        body: Email body text
        thread_id: Original thread ID for threading

    Returns:
        Draft ID if successful, None otherwise
    """
    try:
        # Ensure subject has Re: prefix for replies
        if not subject.lower().startswith("re:"):
            subject = f"Re: {subject}"

        message = MIMEText(body)
        message["to"] = to
        message["subject"] = subject

        raw = base64.urlsafe_b64encode(message.as_bytes()).decode("utf-8")

        draft_body = {"message": {"raw": raw}}
        if thread_id:
            draft_body["message"]["threadId"] = thread_id

        draft = service.users().drafts().create(
            userId="me",
            body=draft_body
        ).execute()

        return draft.get("id")

    except Exception as e:
        print(f"Error creating draft: {e}")
        return None
