"""텔레그램 봇 API를 통한 메시지 발송."""
import requests

from .config import TelegramConfig

API_BASE = "https://api.telegram.org"
REQUEST_TIMEOUT_SECONDS = 10


def send_telegram_message(config: TelegramConfig, text: str) -> None:
    url = f"{API_BASE}/bot{config.bot_token}/sendMessage"
    response = requests.post(
        url,
        data={"chat_id": config.chat_id, "text": text},
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
