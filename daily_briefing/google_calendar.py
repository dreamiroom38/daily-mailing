"""구글 캘린더에서 오늘의 일정을 조회."""
import datetime as dt
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from .config import GoogleCalendarConfig

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


def _build_service(config: GoogleCalendarConfig):
    creds = Credentials(
        token=None,
        refresh_token=config.refresh_token,
        client_id=config.client_id,
        client_secret=config.client_secret,
        token_uri="https://oauth2.googleapis.com/token",
        scopes=SCOPES,
    )
    creds.refresh(Request())
    return build("calendar", "v3", credentials=creds, cache_discovery=False)


def fetch_today_events(config: GoogleCalendarConfig, timezone: str) -> list[dict]:
    """오늘(현지 시간 00:00~24:00) 일정을 시작 시간 순으로 반환."""
    tz = ZoneInfo(timezone)
    now = dt.datetime.now(tz)
    day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    day_end = day_start + dt.timedelta(days=1)

    service = _build_service(config)
    response = (
        service.events()
        .list(
            calendarId=config.calendar_id,
            timeMin=day_start.isoformat(),
            timeMax=day_end.isoformat(),
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    events = []
    for item in response.get("items", []):
        start_info = item.get("start", {})
        if "dateTime" in start_info:
            start_dt = dt.datetime.fromisoformat(start_info["dateTime"]).astimezone(tz)
            time_label = start_dt.strftime("%H:%M")
        else:
            time_label = "종일"

        events.append(
            {
                "time": time_label,
                "summary": item.get("summary", "(제목 없음)"),
                "location": item.get("location", ""),
            }
        )
    return events
