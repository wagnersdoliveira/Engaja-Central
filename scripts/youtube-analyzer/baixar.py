import os
import argparse
import yt_dlp

def baixar_midia(url, formato="mp4", pasta_destino="scripts/youtube-analyzer/saida"):
    os.makedirs(pasta_destino, exist_ok=True)

    print(f"[+] Iniciando download do formato [{formato.upper()}] para a URL: {url}")

    ydl_opts = {
        'outtmpl': os.path.join(pasta_destino, '%(title)s.%(ext)s'),
    }

    if formato.lower() == 'mp3':
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        # Formato MP4 de melhor qualidade combinando vídeo e áudio
        ydl_opts.update({
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        })

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            titulo = info.get('title', 'video')
            print(f"[+] Download concluído com sucesso! Salvo em: {pasta_destino}")
    except Exception as e:
        print(f"[-] Erro ao realizar o download: {e}")

def main():
    parser = argparse.ArgumentParser(description="Baixador de Vídeos (MP4) e Áudios (MP3) do YouTube para a Engaja Central.")
    parser.add_argument("--url", required=True, help="URL do vídeo do YouTube")
    parser.add_argument("--formato", choices=["mp4", "mp3"], default="mp4", help="Formato de saída: mp4 ou mp3")
    parser.add_argument("--pasta", default="scripts/youtube-analyzer/saida", help="Pasta de destino")
    args = parser.parse_args()

    baixar_midia(args.url, formato=args.formato, pasta_destino=args.pasta)

if __name__ == "__main__":
    main()
