"""
Email Processing Pipeline Module

This module orchestrates the complete email processing workflow:
1. Analyze email content with AI
2. Extract meeting details if detected
3. Create calendar event
4. Generate and save draft reply
5. Mark email as processed

Each email is processed exactly once (idempotent).
"""

import logging

from .models import EmailContent, ProcessingResult
from .gmail_client import mark_as_read, create_draft
from .calendar_client import create_calendar_event
from .claude_client import analyze_email
from .meeting_extractor import create_meeting_from_analysis
from .draft_generator import format_confirmation_email


def process_single_email(
    email: EmailContent,
    services: dict,
    config: dict,
    logger: logging.Logger
) -> ProcessingResult:
    """
    Process a single email through the complete pipeline.

    Args:
        email: EmailContent object to process
        services: Dictionary with gmail, calendar, and claude clients
        config: Configuration parameters
        logger: Logger instance

    Returns:
        ProcessingResult with outcomes
    """
    logger.info(f"Processing email: {email.subject[:50]}...")

    try:
        # Step 1: Analyze with AI
        threshold = config.get("ai_confidence_threshold", 0.7)
        ai_model = config.get("ai_model", "claude-3-haiku-20240307")
        analysis = analyze_email(
            services["claude"],
            email.subject,
            email.body,
            threshold,
            ai_model
        )

        # Step 2: Handle non-meeting emails
        if not analysis or not analysis.is_meeting_request:
            logger.info("Not a meeting request - marking as read")
            mark_as_read(services["gmail"], email.message_id)
            return ProcessingResult(success=True, is_meeting=False)

        # Step 3: Create meeting details
        default_duration = config.get("default_duration_minutes", 60)
        meeting = create_meeting_from_analysis(
            analysis.meeting_details,
            config.get("timezone", "UTC"),
            default_duration
        )

        # Step 4: Create calendar event
        calendar_id = config.get("calendar_id", "primary")
        event_id = create_calendar_event(services["calendar"], meeting, calendar_id)
        if event_id:
            logger.info(f"Created calendar event: {event_id}")

        # Step 5: Generate and create draft reply
        sender_name = email.get_sender_name()
        reply_text = format_confirmation_email(meeting, sender_name)

        draft_id = create_draft(
            services["gmail"],
            email.get_sender_email(),
            email.subject,
            reply_text,
            email.thread_id
        )
        if draft_id:
            logger.info(f"Created draft reply: {draft_id}")

        # Step 6: Mark email as read
        mark_as_read(services["gmail"], email.message_id)
        logger.info("Email marked as read")

        return ProcessingResult(
            success=True,
            is_meeting=True,
            calendar_event_id=event_id,
            draft_id=draft_id
        )

    except Exception as e:
        logger.error(f"Error processing email: {e}")
        # Still mark as read to avoid reprocessing
        mark_as_read(services["gmail"], email.message_id)
        return ProcessingResult(success=False, is_meeting=False, error=str(e))
