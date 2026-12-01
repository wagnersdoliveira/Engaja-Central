import os
import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def main():
    creds = None
    token_path = 'token.json'

    client_secrets_file = None
    for f in os.listdir('.'):
        if f.startswith('client_secret_') and f.endswith('.json'):
            client_secrets_file = f
            break

    if not client_secrets_file:
        print("Erro: Arquivo client_secret_*.json não encontrado!")
        return

    print(f"Usando credencial: {client_secrets_file}")

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(client_secrets_file, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)

    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    print('Buscando os próximos eventos na sua agenda...')
    events_result = service.events().list(
        calendarId='primary', timeMin=now,
        maxResults=10, singleEvents=True,
        orderBy='startTime').execute()
    events = events_result.get('items', [])

    if not events:
        print('Nenhum evento futuro encontrado.')
        return

    print('\nPróximos eventos:')
    for event in events:
        start = event['start'].get('dateTime', event['start'].get('date'))
        print(f"{start} - {event.get('summary', 'Sem Título')}")

if __name__ == '__main__':
    main()
