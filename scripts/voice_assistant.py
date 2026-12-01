import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import pyttsx3
import speech_recognition as sr
import sys
import os

if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Inicializar motor de fala (Text-to-Speech)
try:
    tts_engine = pyttsx3.init()
    voices = tts_engine.getProperty('voices')
    for voice in voices:
        if 'portuguese' in voice.name.lower() or 'brazil' in voice.id.lower():
            tts_engine.setProperty('voice', voice.id)
            break
    tts_engine.setProperty('rate', 175)
except Exception as e:
    print(f"Aviso TTS: {e}")

def falar(texto):
    print(f"\n[Jarvis]: {texto}")
    try:
        tts_engine.say(texto)
        tts_engine.runAndWait()
    except Exception as e:
        print(f"Erro ao falar: {e}")

def ouvir_com_sounddevice(duration=5, samplerate=44100):
    print(f"\n🔵 [Jarvis] Gravando áudio por {duration} segundos... Pode falar!")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()

    filename = "pergunta_jarvis.wav"
    wav.write(filename, samplerate, audio)

    r = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        audio_data = r.record(source)
        try:
            texto = r.recognize_google(audio_data, language='pt-BR')
            print(f"🗣️ Você disse: {texto}")
            return texto.lower()
        except Exception as e:
            print("Não consegui entender o áudio. Tente novamente.")
            return ""

def main():
    falar("Olá Wagner! Sistema Jarvis ativado. Pressione Enter sempre que quiser falar comigo.")

    while True:
        print("\n-----------------------------------------")
        opcao = input("Pressione [ENTER] para falar com o Jarvis (ou digite 'sair'): ")

        if opcao.lower() == 'sair':
            falar("Até logo, Wagner!")
            break

        comando = ouvir_com_sounddevice(duration=6)

        if not comando:
            continue

        if 'jarvis' in comando or 'olá' in comando or 'ajuda' in comando or 'status' in comando or 'vídeo' in comando:
            resposta = f"Compreendido, Wagner! Ouvi você dizer: '{comando}'. Como posso ajudar nos projetos da Engaja Central?"
            if 'status' in comando:
                resposta = "Todos os repositórios e sistemas estão operacionais, Wagner."
            elif 'vídeo' in comando or 'conteúdo' in comando:
                resposta = "Módulo de vídeo pronto. Envie os detalhes para elaborarmos os takes."

            falar(resposta)
        else:
            falar(f"Entendido, Wagner: {comando}. Processando na Engaja Central.")

if __name__ == '__main__':
    main()
