"""일정/지표 데이터를 메시지 본문(텍스트/HTML)으로 변환."""
from html import escape


def _format_calendar_lines(events: list[dict] | None) -> list[str]:
    if events is None:
        return ["- 일정 정보를 가져오지 못했습니다."]
    if not events:
        return ["- 오늘 예정된 일정이 없습니다."]

    lines = []
    for event in events:
        location = f" @ {event['location']}" if event.get("location") else ""
        lines.append(f"- [{event['time']}] {event['summary']}{location}")
    return lines


def _format_market_lines(indicators: list[dict]) -> list[str]:
    if not indicators:
        return ["- 경제 지표 정보를 가져오지 못했습니다."]

    lines = []
    for item in indicators:
        if "error" in item:
            lines.append(f"- {item['label']}: 조회 실패 ({item['error']})")
            continue
        sign = "+" if item["change"] >= 0 else ""
        lines.append(
            f"- {item['label']}: {item['value']:.2f} "
            f"({sign}{item['change']:.2f}, {sign}{item['change_pct']:.2f}%)"
        )
    return lines


def build_plain_message(date_str: str, events: list[dict] | None, indicators: list[dict]) -> str:
    parts = [
        f"[데일리 브리핑] {date_str}",
        "",
        "[오늘 일정]",
        *_format_calendar_lines(events),
        "",
        "[주요 경제 지표]",
        *_format_market_lines(indicators),
    ]
    return "\n".join(parts)


def build_html_message(date_str: str, events: list[dict] | None, indicators: list[dict]) -> str:
    calendar_html = "".join(f"<li>{escape(line[2:])}</li>" for line in _format_calendar_lines(events))
    market_html = "".join(f"<li>{escape(line[2:])}</li>" for line in _format_market_lines(indicators))

    return f"""
    <html>
      <body style="font-family: sans-serif; line-height: 1.5;">
        <h2>📅 데일리 브리핑 - {escape(date_str)}</h2>
        <h3>오늘 일정</h3>
        <ul>{calendar_html}</ul>
        <h3>주요 경제 지표</h3>
        <ul>{market_html}</ul>
      </body>
    </html>
    """
