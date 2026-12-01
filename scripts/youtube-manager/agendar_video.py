import os
import datetime
import pickle
from google.auth.transport.requests import Request
from google_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# Configurações de segurança
CREDENTIALS_FILE = 'credentials.json'
TOKEN_FILE = 'token.pickle'
SCOPES = [
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube'
]

def get_authenticated_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(creds, token)

    return build('youtube', 'v3', credentials=creds)

def agendar_video(caminho_video, titulo, descricao, data_agendamento_iso, categoria_id="22"):
    """
    Agendamento de vídeo no YouTube.
    data_agendamento_iso deve estar no formato: 2026-11-10T09:00:00-03:00
    """
    youtube = get_authenticated_service()

    request_body = {
        "snippet": {
            "title": titulo,
            "description": descricao,
            "categoryId": categoria_id
        },
        "status": {
            "privacyStatus": "private", # Obrigatório para agendamento
            "publishAt": data_agendamento_iso,
            "selfDeclaredMadeForKids": False
        }
    }

    media = MediaFileUpload(caminho_video, chunksize=-1, resumable=True)

    print(f"Iniciando upload de: {titulo}...")

    request = youtube.videos().insert(
        part="snippet,status",
        body=request_body,
        media_body=media
    )

    response = request.execute()

    print(f"Vídeo agendado com sucesso!")
    print(f"ID do Vídeo: {response.get('id')}")
    print(f"URL: https://youtu.be/{response.get('id')}")
    return response

if __name__ == "__main__":
    # Exemplo de uso (substitua pelos dados reais na chamada)
    # python agendar_video.py --video "meu_video.mp4" --titulo "Teste" --data "2026-11-10T09:00:00-03:00"
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--titulo", required=True)
    parser.add_argument("--descricao", default="Inscreva-se no canal")
    parser.add_argument("--data", required=True) # Ex: 2026-11-10T09:00:00-03:00

    args = parser.parse_args()

    agendar_video(args.video, args.titulo, args.descricao, args.data)
