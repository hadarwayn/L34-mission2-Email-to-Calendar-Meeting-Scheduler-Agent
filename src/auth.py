"""
Google OAuth 2.0 Authentication Module

This module handles OAuth 2.0 authentication for Gmail and Calendar APIs.
On first run, it opens a browser for user authorization.
Subsequent runs use the saved token for automatic authentication.

OAuth Scopes:
- gmail.readonly: Read email messages
- gmail.modify: Mark emails as read
- gmail.compose: Create draft replies
- calendar.events: Create calendar events
"""

import os
from pathlib import Path
from typing import Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build, Resource

from .utils.config import get_credentials_path, get_token_path


# OAuth scopes required by the agent
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/calendar.events",
]


def get_google_credentials() -> Credentials:
    """
    Get valid Google OAuth credentials.

    On first run, opens a browser for user authorization.
    Saves token for subsequent runs.

    Returns:
        Valid Google OAuth credentials

    Raises:
        FileNotFoundError: If credentials.json is missing
    """
    creds: Optional[Credentials] = None
    token_path = get_token_path()
    credentials_path = get_credentials_path()

    # Check for existing token
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    # Refresh or get new credentials if needed
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                raise FileNotFoundError(
                    f"OAuth credentials not found at {credentials_path}.\n"
                    "Please download credentials.json from Google Cloud Console\n"
                    "and place it in the secrets/ directory."
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                str(credentials_path), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token for next run
        token_path.parent.mkdir(parents=True, exist_ok=True)
        with open(token_path, "w") as token_file:
            token_file.write(creds.to_json())

    return creds


def get_gmail_service() -> Resource:
    """
    Get authenticated Gmail API service.

    Returns:
        Gmail API service resource
    """
    creds = get_google_credentials()
    return build("gmail", "v1", credentials=creds)


def get_calendar_service() -> Resource:
    """
    Get authenticated Google Calendar API service.

    Returns:
        Calendar API service resource
    """
    creds = get_google_credentials()
    return build("calendar", "v3", credentials=creds)
