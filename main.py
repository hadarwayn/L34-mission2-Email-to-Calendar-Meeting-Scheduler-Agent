#!/usr/bin/env python3
"""
Email-to-Calendar Meeting Scheduler Agent - Main Entry Point

This autonomous agent monitors Gmail for meeting requests, extracts details
using Claude AI, creates Google Calendar events, and drafts professional replies.

Usage:
    python main.py

The agent runs continuously, polling for new emails at a configurable interval.
Press Ctrl+C to stop gracefully.

Configuration:
    All settings are in config/parameters.json
    - Polling interval: 10-600 seconds (default: 30)
    - Email age filter: 0.25-365 days (default: 1 day)
    - See config file for all options
"""

import signal
import sys
import time
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from src.auth import get_gmail_service, get_calendar_service
from src.claude_client import get_claude_client
from src.gmail_client import fetch_unread_emails
from src.email_processor import process_single_email
from src.utils.config import load_parameters, print_config
from src.utils.logger import setup_logger, print_log_status


# Global flag for graceful shutdown
shutdown_requested = False


def signal_handler(signum, frame):
    """Handle shutdown signals gracefully."""
    global shutdown_requested
    shutdown_requested = True
    print("\n\nShutdown requested. Finishing current cycle...")


def run_agent_loop(services: dict, config: dict, logger) -> None:
    """
    Main agent loop that polls for emails and processes them.

    Args:
        services: Dictionary containing gmail, calendar, and claude clients
        config: Configuration parameters (validated)
        logger: Logger instance
    """
    global shutdown_requested

    # Get config values
    polling_interval = config["polling_interval_seconds"]
    max_emails = config["max_emails_per_cycle"]
    max_age_days = config["email_max_age_days"]
    labels = config["email_labels"]

    logger.info("Agent loop started")
    print(f"\nPolling every {polling_interval} seconds...")
    print(f"Checking emails from last {max_age_days} day(s)")
    print("Press Ctrl+C to stop\n")

    while not shutdown_requested:
        try:
            # Fetch unread emails with filters
            emails = fetch_unread_emails(
                service=services["gmail"],
                max_count=max_emails,
                max_age_days=max_age_days,
                labels=labels
            )

            if emails:
                logger.info(f"Found {len(emails)} unread email(s)")
                print(f"\nProcessing {len(emails)} email(s)...")

                for email in emails:
                    if shutdown_requested:
                        break
                    process_single_email(email, services, config, logger)
            else:
                logger.debug("No unread emails found")

            # Wait for next cycle
            if not shutdown_requested:
                time.sleep(polling_interval)

        except Exception as e:
            logger.error(f"Error in agent loop: {e}")
            print(f"Error: {e}")
            time.sleep(polling_interval)


def main():
    """Initialize services and start the agent."""
    print("=" * 60)
    print("  Email-to-Calendar Meeting Scheduler Agent")
    print("=" * 60)

    # Setup signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)

    # Load configuration first
    print("\nLoading configuration...")
    config = load_parameters()

    # Initialize logger with config
    logger = setup_logger("agent")
    logger.info("Starting Email-to-Calendar Agent")

    # Print active configuration
    print_config(config)

    # Initialize services
    print("\nInitializing services...")
    try:
        gmail = get_gmail_service()
        print("  Gmail API: OK")

        calendar = get_calendar_service()
        print("  Calendar API: OK")

        claude = get_claude_client()
        print("  Claude AI: OK")

        services = {
            "gmail": gmail,
            "calendar": calendar,
            "claude": claude
        }

    except Exception as e:
        logger.error(f"Failed to initialize services: {e}")
        print(f"\nError: {e}")
        sys.exit(1)

    logger.info("All services initialized")
    print("\nAll services ready!")

    # Start agent loop
    run_agent_loop(services, config, logger)

    # Cleanup
    print("\nAgent stopped.")
    print_log_status(logger)
    logger.info("Agent shutdown complete")


if __name__ == "__main__":
    main()
