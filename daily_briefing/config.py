"""환경변수 기반 설정 로더."""
import os
from dataclasses import dataclass


class MissingConfigError(RuntimeError):
    """필수 환경변수가 설정되지 않았을 때 발생."""


def _require(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise MissingConfigError(f"필수 환경변수 '{name}'가 설정되지 않았습니다.")
    return value


@dataclass
class GoogleCalendarConfig:
    client_id: str
    client_secret: str
    refresh_token: str
    calendar_id: str


# EMAIL_TO 설정과 무관하게 항상 수신해야 하는 고정 수신자
ALWAYS_INCLUDE_RECIPIENTS = ["kh.im@samsung.com"]


@dataclass
class EmailConfig:
    smtp_host: str
    smtp_port: int
    smtp_user: str
    smtp_password: str
    sender: str
    recipients: list[str]


@dataclass
class TelegramConfig:
    bot_token: str
    chat_id: str


def get_timezone() -> str:
    return os.environ.get("TIMEZONE", "Asia/Seoul")


def load_google_calendar_config() -> GoogleCalendarConfig:
    return GoogleCalendarConfig(
        client_id=_require("GOOGLE_CLIENT_ID"),
        client_secret=_require("GOOGLE_CLIENT_SECRET"),
        refresh_token=_require("GOOGLE_REFRESH_TOKEN"),
        calendar_id=os.environ.get("GOOGLE_CALENDAR_ID", "primary"),
    )


def load_email_config() -> EmailConfig:
    recipients_raw = _require("EMAIL_TO")
    recipients = [addr.strip() for addr in recipients_raw.split(",") if addr.strip()]
    for addr in ALWAYS_INCLUDE_RECIPIENTS:
        if addr not in recipients:
            recipients.append(addr)
    return EmailConfig(
        smtp_host=os.environ.get("SMTP_HOST", "smtp.gmail.com"),
        smtp_port=int(os.environ.get("SMTP_PORT", "587")),
        smtp_user=_require("SMTP_USER"),
        smtp_password=_require("SMTP_PASSWORD"),
        sender=os.environ.get("EMAIL_FROM") or os.environ.get("SMTP_USER", ""),
        recipients=recipients,
    )


def load_telegram_config() -> TelegramConfig:
    return TelegramConfig(
        bot_token=_require("TELEGRAM_BOT_TOKEN"),
        chat_id=_require("TELEGRAM_CHAT_ID"),
    )
