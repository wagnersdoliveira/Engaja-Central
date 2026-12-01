import os
import sys
import argparse
from youtube_transcript_api import YouTubeTranscriptApi
import yt_dlp

def extrair_id_video(url):
    if "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    elif "watch?v=" in url:
        return url.split("watch?v=")[1].split("&")[0]
    return url

def obter_transcricao(url_ou_id):
    video_id = extrair_id_video(url_ou_id)
    print(f"[+] Baixando transcrição do vídeo ID: {video_id}...")
    try:
        # Tenta português, depois inglês ou automático
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['pt', 'en'])
        texto_completo = " ".join([item['text'] for item in transcript_list])
        return texto_completo
    except Exception as e:
        print(f"[-] Erro ao obter transcrição via API direta: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Extrai transcrições e insights de vídeos do YouTube para a Engaja Central.")
    parser.add_argument("--url", required=True, help="URL do vídeo do YouTube")
    parser.add_argument("--saida", default="saida_transcricao.txt", help="Arquivo de saída")
    args = parser.parse_args()

    os.makedirs("scripts/youtube-analyzer/saida", exist_ok=True)
    caminho_saida = os.path.join("scripts/youtube-analyzer/saida", args.saida)

    transcricao = obter_transcricao(args.url)
    if transcricao:
        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(transcricao)
        print(f"[+] Transcrição salva com sucesso em: {caminho_saida}")
        print(f"[+] Total de caracteres: {len(transcricao)}")
    else:
        print("[-] Não foi possível extrair a transcrição deste vídeo.")

if __name__ == "__main__":
    main()
