"""
Configuration Management Module

This module handles:
- Loading parameters from config/parameters.json
- Validating all configuration values against limits
- Accessing secrets from secrets/ directory
- Providing paths for credentials and tokens

All paths are RELATIVE to the project root for portability.
All parameters are validated and constrained to safe ranges.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any


def get_project_root() -> Path:
    """Get the project root directory."""
    return Path(__file__).resolve().parent.parent.parent


def get_config_path() -> Path:
    """Get path to config directory."""
    return get_project_root() / "config"


def get_secrets_path() -> Path:
    """Get path to secrets directory."""
    return get_project_root() / "secrets"


def get_credentials_path() -> Path:
    """Get path to OAuth credentials file."""
    return get_secrets_path() / "credentials.json"


def get_token_path() -> Path:
    """Get path to OAuth token file."""
    return get_secrets_path() / "token.json"


def get_env_path() -> Path:
    """Get path to .env file."""
    return get_secrets_path() / ".env"


def _clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min and max."""
    return max(min_val, min(max_val, value))


def load_parameters() -> Dict[str, Any]:
    """
    Load and validate configuration parameters.

    Returns:
        Flat dictionary of validated configuration parameters
    """
    params_path = get_config_path() / "parameters.json"

    if params_path.exists():
        with open(params_path, "r") as f:
            raw = json.load(f)
    else:
        raw = {}

    # Build validated flat config
    config = {}

    # Polling settings
    polling = raw.get("polling", {})
    config["polling_interval_seconds"] = int(_clamp(
        polling.get("interval_seconds", 30), 10, 600
    ))

    # Email filter settings
    email_filter = raw.get("email_filter", {})
    config["email_max_age_days"] = float(_clamp(
        email_filter.get("max_age_days", 1), 0.25, 365
    ))
    config["max_emails_per_cycle"] = int(_clamp(
        email_filter.get("max_emails_per_cycle", 10), 1, 50
    ))
    config["email_labels"] = email_filter.get("labels", ["INBOX"])

    # AI settings
    ai = raw.get("ai", {})
    config["ai_confidence_threshold"] = float(_clamp(
        ai.get("confidence_threshold", 0.70), 0.5, 0.99
    ))
    config["ai_model"] = ai.get("model", "claude-3-haiku-20240307")

    # Calendar settings
    calendar = raw.get("calendar", {})
    config["timezone"] = calendar.get("timezone", "UTC")
    config["calendar_id"] = calendar.get("calendar_id", "primary")
    config["default_duration_minutes"] = int(_clamp(
        calendar.get("default_duration_minutes", 60), 15, 480
    ))

    # Email reply settings
    email_reply = raw.get("email_reply", {})
    config["draft_auto_send"] = False  # NEVER allow auto-send
    config["include_calendar_link"] = email_reply.get("include_calendar_link", True)

    # Reliability settings
    reliability = raw.get("reliability", {})
    config["max_retries"] = int(_clamp(
        reliability.get("max_retries", 3), 1, 10
    ))
    config["retry_delay_seconds"] = int(_clamp(
        reliability.get("retry_delay_seconds", 2), 1, 30
    ))

    # Logging settings
    logging_cfg = raw.get("logging", {})
    level = logging_cfg.get("level", "INFO").upper()
    if level not in ["DEBUG", "INFO", "WARNING", "ERROR"]:
        level = "INFO"
    config["logging_level"] = level
    config["max_lines_per_file"] = logging_cfg.get("max_lines_per_file", 1000)
    config["max_log_files"] = logging_cfg.get("max_log_files", 5)

    return config


def get_secret(secret_name: str) -> str:
    """
    Get a secret value from environment or .env file.

    Args:
        secret_name: Name of the secret to retrieve

    Returns:
        Secret value

    Raises:
        ValueError: If secret is not found
    """
    from dotenv import load_dotenv

    env_path = get_env_path()
    if env_path.exists():
        load_dotenv(env_path)

    value = os.getenv(secret_name)
    if not value:
        raise ValueError(f"Secret '{secret_name}' not found in environment or .env")

    return value


def print_config(config: Dict[str, Any]) -> None:
    """Print current configuration for user verification."""
    print("\nActive Configuration:")
    print(f"  Polling interval: {config['polling_interval_seconds']} seconds")
    print(f"  Email max age: {config['email_max_age_days']} days")
    print(f"  Max emails/cycle: {config['max_emails_per_cycle']}")
    print(f"  AI confidence: {config['ai_confidence_threshold']}")
    print(f"  Timezone: {config['timezone']}")
    print(f"  Calendar: {config['calendar_id']}")
