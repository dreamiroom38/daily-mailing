"""주요 경제 지표(환율, 금리, 주가지수)를 조회."""
import yfinance as yf

# 라벨: (야후 파이낸스 티커, 표시 단위 나눔값)
# ^TNX(미국 10년물 국채 금리 지수)는 실제 금리의 10배 값으로 제공되므로 10으로 나눔
INDICATORS = [
    ("원/달러 환율", "KRW=X", 1),
    ("미국 10년물 국채 금리(%)", "^TNX", 10),
    ("S&P500 지수", "^GSPC", 1),
    ("나스닥100 지수", "^NDX", 1),
]


def fetch_market_indicators() -> list[dict]:
    results = []
    for label, ticker, divisor in INDICATORS:
        try:
            history = yf.Ticker(ticker).history(period="5d")
            if history.empty:
                raise ValueError("가격 데이터를 가져오지 못했습니다.")

            last_close = float(history["Close"].iloc[-1]) / divisor
            if len(history) > 1:
                prev_close = float(history["Close"].iloc[-2]) / divisor
            else:
                prev_close = last_close

            change = last_close - prev_close
            change_pct = (change / prev_close * 100) if prev_close else 0.0

            results.append(
                {
                    "label": label,
                    "value": last_close,
                    "change": change,
                    "change_pct": change_pct,
                }
            )
        except Exception as exc:  # noqa: BLE001 - 지표 하나 실패가 전체를 막지 않도록 함
            results.append({"label": label, "error": str(exc)})
    return results
