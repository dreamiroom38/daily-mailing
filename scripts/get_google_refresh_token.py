"""
GOOGLE_REFRESH_TOKEN 값을 최초 1회 발급받기 위한 도우미 스크립트.

사용법:
  1. Google Cloud Console에서 OAuth 클라이언트(데스크톱 앱 유형)를 생성하고
     Google Calendar API를 활성화합니다.
  2. 아래 두 환경변수를 설정한 뒤 이 스크립트를 로컬(브라우저 사용 가능한 환경)에서 실행합니다.
       GOOGLE_CLIENT_ID
       GOOGLE_CLIENT_SECRET
  3. 브라우저가 열리면 캘린더를 조회할 구글 계정으로 로그인/동의합니다.
  4. 출력된 refresh_token 값을 GOOGLE_REFRESH_TOKEN 환경변수(또는 .env)에 저장합니다.
"""
import os

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


def main() -> None:
    client_id = os.environ["GOOGLE_CLIENT_ID"]
    client_secret = os.environ["GOOGLE_CLIENT_SECRET"]

    client_config = {
        "installed": {
            "client_id": client_id,
            "client_secret": client_secret,
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost"],
        }
    }

    flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
    credentials = flow.run_local_server(port=0)

    print("\n발급된 GOOGLE_REFRESH_TOKEN 값:")
    print(credentials.refresh_token)


if __name__ == "__main__":
    main()
