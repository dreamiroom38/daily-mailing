"""매일 아침 캘린더 일정 + 경제 지표를 이메일/텔레그램으로 발송하는 진입점."""
import datetime as dt
import logging
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

from . import config as cfg
from .email_sender import send_email
from .formatter import build_html_message, build_plain_message
from .google_calendar import fetch_today_events
from .market_data import fetch_market_indicators
from .telegram_sender import send_telegram_message

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    load_dotenv()  # 로컬 실행 시 .env 파일을 사용하고 싶을 때 (없어도 무시됨)

    timezone = cfg.get_timezone()
    today = dt.datetime.now(ZoneInfo(timezone))
    date_str = today.strftime("%Y-%m-%d (%a)")

    events = None
    try:
        calendar_config = cfg.load_google_calendar_config()
        events = fetch_today_events(calendar_config, timezone)
    except Exception:
        logger.exception("구글 캘린더 일정을 가져오는 데 실패했습니다.")

    try:
        indicators = fetch_market_indicators()
    except Exception:
        logger.exception("경제 지표를 가져오는 데 실패했습니다.")
        indicators = []

    plain_body = build_plain_message(date_str, events, indicators)
    html_body = build_html_message(date_str, events, indicators)
    subject = f"[데일리 브리핑] {date_str} 일정 및 경제 지표"

    try:
        email_config = cfg.load_email_config()
        send_email(email_config, subject, plain_body, html_body)
        logger.info("이메일 발송 완료")
    except Exception:
        logger.exception("이메일 발송 실패")

    try:
        telegram_config = cfg.load_telegram_config()
        send_telegram_message(telegram_config, plain_body)
        logger.info("텔레그램 발송 완료")
    except Exception:
        logger.exception("텔레그램 발송 실패")


if __name__ == "__main__":
    main()
