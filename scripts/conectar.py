import os

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/calendar']

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLIENT_SECRET_FILE = os.path.join(
    BASE_DIR,
    'client_secret_91524830227-621vujp8q31sed9g9ous5hvr7gepsqhb.apps.googleusercontent.com.json',
)
TOKEN_PATH = os.path.join(BASE_DIR, 'token.json')


def main():
    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
    creds = flow.run_local_server(port=0)

    with open(TOKEN_PATH, 'w') as token:
        token.write(creds.to_json())
    print("GOOGLE_CALENDAR_CONECTADO_COM_SUCESSO")


if __name__ == '__main__':
    main()
