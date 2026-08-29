# daily-mailing

매일 아침 오늘의 구글 캘린더 일정과 주요 경제 지표(원/달러 환율, 미국 10년물 국채 금리, S&P500, 나스닥100)를
조회하여 이메일과 텔레그램으로 발송하는 파이썬 스크립트입니다.

## 구성

```
daily_briefing/
  config.py            # 환경변수 로딩
  google_calendar.py   # 구글 캘린더 오늘 일정 조회 (OAuth)
  market_data.py        # 야후 파이낸스로 경제 지표 조회
  formatter.py          # 텍스트/HTML 메시지 생성
  email_sender.py        # SMTP 이메일 발송
  telegram_sender.py     # 텔레그램 봇 API 발송
  main.py                # 진입점 (python -m daily_briefing.main)
scripts/
  get_google_refresh_token.py  # 구글 refresh token 최초 1회 발급용 도우미
.github/workflows/daily_briefing.yml  # 매일 07:00 KST 자동 실행 예시
```

## 설치

```bash
pip install -r requirements.txt
```

## 환경변수 설정

`.env.example`을 참고하여 `.env` 파일을 만들거나, 실행 환경(예: GitHub Actions Secrets)에 아래 값을 설정하세요.

### 구글 캘린더 (OAuth)

1. [Google Cloud Console](https://console.cloud.google.com/)에서 프로젝트를 만들고 **Google Calendar API**를 활성화합니다.
2. OAuth 동의 화면을 설정하고, **OAuth 클라이언트 ID**(애플리케이션 유형: 데스크톱 앱)를 생성합니다.
3. 발급받은 클라이언트 ID/보안 비밀을 환경변수로 설정한 뒤, 아래 스크립트를 로컬에서 1회 실행하여 refresh token을 발급받습니다.

   ```bash
   export GOOGLE_CLIENT_ID=...
   export GOOGLE_CLIENT_SECRET=...
   python scripts/get_google_refresh_token.py
   ```

4. 출력된 값을 `GOOGLE_REFRESH_TOKEN`으로 저장합니다. 이후에는 이 refresh token으로 자동 갱신되므로 다시 로그인할 필요가 없습니다.

### 이메일 (SMTP)

Gmail을 사용할 경우 [앱 비밀번호](https://myaccount.google.com/apppasswords)를 발급받아 `SMTP_PASSWORD`에 사용하세요.

### 텔레그램

1. [@BotFather](https://t.me/BotFather)에게 `/newbot`으로 봇을 생성하고 발급받은 토큰을 `TELEGRAM_BOT_TOKEN`에 설정합니다.
2. 메시지를 받을 본인 계정 또는 채널의 chat id를 `TELEGRAM_CHAT_ID`에 설정합니다.
   (봇과 먼저 대화를 시작한 뒤 `https://api.telegram.org/bot<TOKEN>/getUpdates`로 chat id를 확인할 수 있습니다.)

## 필요한 환경변수 목록

| 변수 | 설명 |
| --- | --- |
| `GOOGLE_CLIENT_ID` | 구글 OAuth 클라이언트 ID |
| `GOOGLE_CLIENT_SECRET` | 구글 OAuth 클라이언트 보안 비밀 |
| `GOOGLE_REFRESH_TOKEN` | 구글 OAuth refresh token |
| `GOOGLE_CALENDAR_ID` | 조회할 캘린더 ID (기본값 `primary`) |
| `TIMEZONE` | IANA 시간대 (기본값 `Asia/Seoul`) |
| `SMTP_HOST` | SMTP 서버 (기본값 `smtp.gmail.com`) |
| `SMTP_PORT` | SMTP 포트 (기본값 `587`) |
| `SMTP_USER` | SMTP 로그인 계정 |
| `SMTP_PASSWORD` | SMTP 비밀번호(앱 비밀번호) |
| `EMAIL_FROM` | 발신자 이메일 (미설정 시 `SMTP_USER` 사용) |
| `EMAIL_TO` | 수신자 이메일 (쉼표로 여러 명 지정 가능) |

> `kh.im@samsung.com`은 `EMAIL_TO` 설정과 무관하게 항상 수신자 목록에 포함됩니다 (`daily_briefing/config.py`의 `ALWAYS_INCLUDE_RECIPIENTS`).
| `TELEGRAM_BOT_TOKEN` | 텔레그램 봇 토큰 |
| `TELEGRAM_CHAT_ID` | 텔레그램 수신 chat id |

## 실행

```bash
python -m daily_briefing.main
```

이메일 또는 텔레그램 중 한쪽 발송이 실패해도 나머지는 계속 진행되며, 실패 내용은 로그로 출력됩니다.
캘린더 조회나 경제 지표 조회가 실패한 경우에도 해당 항목만 "조회 실패"로 표시되고 나머지는 정상적으로 발송됩니다.

## 자동 실행 (GitHub Actions)

`.github/workflows/daily_briefing.yml`에 매일 07:00(KST) 실행 예시가 포함되어 있습니다.
저장소 Settings → Secrets and variables → Actions에 위 환경변수들을 Secret으로 등록하면 자동으로 매일 발송됩니다.

다른 스케줄러(cron, Cloud Scheduler 등)를 사용해도 무방하며, 이 경우 위 환경변수만 설정된 상태로
`python -m daily_briefing.main`을 실행하면 됩니다.
