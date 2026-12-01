import os
import sys
import whisper
from moviepy.editor import VideoFileClip, AudioFileClip

# Pastas de trabalho
PASTA_ENTRADA = "E:/Engaja-Central/entrada-midia"
PASTA_SAIDA = "E:/Engaja-Central/saida-midia"

def transcrever_arquivo(caminho_arquivo):
    print(f"\n[1/3] Carregando modelo Whisper (base) para transcrição...")
    model = whisper.load_model("base")

    print(f"[2/3] Transcrevendo o arquivo: {os.path.basename(caminho_arquivo)}...")
    result = model.transcribe(caminho_arquivo, language="pt", task="transcribe")

    nome_base = os.path.splitext(os.path.basename(caminho_arquivo))[0]
    caminho_txt = os.path.join(PASTA_SAIDA, f"{nome_base}_transcricao.txt")
    caminho_srt = os.path.join(PASTA_SAIDA, f"{nome_base}_legenda.srt")

    # Salvar texto simples
    with open(caminho_txt, "w", encoding="utf-8") as f:
        f.write(result["text"])

    # Salvar legendas em formato SRT
    with open(caminho_srt, "w", encoding="utf-8") as f:
        for i, segment in enumerate(result["segments"], start=1):
            start_time = formatar_tempo(segment["start"])
            end_time = formatar_tempo(segment["end"])
            f.write(f"{i}\n{start_time} --> {end_time}\n{segment['text'].strip()}\n\n")

    print(f"[3/3] Transcrição concluída com sucesso!")
    print(f"📄 Texto salvo em: {caminho_txt}")
    print(f"🎬 Legendas salvas em: {caminho_srt}")
    return caminho_txt

def formatar_tempo(segundos):
    horas = int(segundos // 3600)
    minutos = int((segundos % 3600) // 60)
    secs = int(segundos % 60)
    milissegundos = int((segundos - int(segundos)) * 1000)
    return f"{horas:02d}:{minutos:02d}:{secs:02d},{milissegundos:03d}"

def recortar_video(caminho_video, inicio_seg, fim_seg):
    print(f"\n✂️ Recortando vídeo de {inicio_seg}s até {fim_seg}s...")
    clip = VideoFileClip(caminho_video)
    subclip = clip.subclip(inicio_seg, fim_seg)
    nome_base = os.path.splitext(os.path.basename(caminho_video))[0]
    caminho_saida = os.path.join(PASTA_SAIDA, f"{nome_base}_recortado.mp4")
    subclip.write_videofile(caminho_saida, codec="libx264", audio_codec="aac")
    print(f"✅ Vídeo recortado salvo em: {caminho_saida}")
    return caminho_saida

if __name__ == "__main__":
    print("=== Engaja Media Processor ===")
    if not os.path.exists(PASTA_ENTRADA):
        os.makedirs(PASTA_ENTRADA)
    if not os.path.exists(PASTA_SAIDA):
        os.makedirs(PASTA_SAIDA)

    arquivos = os.listdir(PASTA_ENTRADA)
    if not arquivos:
        print(f"\n📂 A pasta '{PASTA_ENTRADA}' está vazia.")
        print("Coloque seus vídeos ou áudios (.mp4, .mp3, .wav) dentro dela e execute o script novamente!")
    else:
        print(f"\nArquivos encontrados em '{PASTA_ENTRADA}':")
        for i, f in enumerate(arquivos):
            print(f"[{i+1}] {f}")

        escolha = input("\nDigite o número do arquivo que deseja transcrever: ")
        try:
            idx = int(escolha) - 1
            arquivo_escolhido = os.path.join(PASTA_ENTRADA, arquivos[idx])
            transcrever_arquivo(arquivo_escolhido)
        except Exception as e:
            print(f"❌ Opção inválida ou erro: {e}")
