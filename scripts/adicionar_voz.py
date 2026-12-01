import os
import pyttsx3
from moviepy import VideoFileClip, AudioFileClip, CompositeAudioClip

def adicionar_voz_ao_video():
    video_path = "E:/Engaja-Central/saida-midia/Reels_Vale_Dos_Ossos_Secos.mp4"
    audio_path = "E:/Engaja-Central/saida-midia/narracao_voz.wav"
    output_path = "E:/Engaja-Central/saida-midia/Reels_Vale_Dos_Ossos_Secos_Com_Voz.mp4"

    if not os.path.exists(video_path):
        print("❌ Vídeo base não encontrado!")
        return

    print("[1/3] Sintetizando narração em voz...")
    texto_narracao = "Ezequiel trinta e sete. Pode esses ossos reviver? Houve um ruído, um som de tremor. E os ossos se ajuntaram, osso com osso. E vieram à vida, um exército grandioso."

    # Usar pyttsx3 para gerar arquivo de áudio WAV da narração
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'portuguese' in voice.name.lower() or 'brazil' in voice.id.lower():
            engine.setProperty('voice', voice.id)
            break
    engine.setProperty('rate', 160)
    engine.save_to_file(texto_narracao, audio_path)
    engine.runAndWait()
    print("✅ Narração gerada com sucesso!")

    print("[2/3] Combinando narração com o vídeo...")
    video = VideoFileClip(video_path)
    audio_narracao = AudioFileClip(audio_path)

    # Ajustar duração do áudio ao vídeo se necessário
    video_com_audio = video.with_audio(audio_narracao)

    print("[3/3] Exportando vídeo final com voz...")
    video_com_audio.write_videofile(
        output_path,
        fps=30,
        codec="libx264",
        audio_codec="aac"
    )

    print(f"\n✨ VÍDEO COM VOZ CRIADO COM SUCESSO!")
    print(f"📁 Salvo em: {output_path}")

if __name__ == "__main__":
    adicionar_voz_ao_video()
