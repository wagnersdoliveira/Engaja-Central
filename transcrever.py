from faster_whisper import WhisperModel

model_size = "base"
model = WhisperModel(model_size, device="cpu", compute_type="int8")

audio_path = r"E:\Engaja-Central\audio_para_transcrever.wav"

segments, info = model.transcribe(audio_path, language="pt", beam_size=5)

print(f"Idioma detectado: {info.language} (probabilidade: {info.language_probability:.2f})")
print("-" * 50)

transcricao = []
for segment in segments:
    print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
    transcricao.append(segment.text)

texto_completo = " ".join(transcricao)
print("-" * 50)
print("TRANSCRIÇÃO COMPLETA:")
print(texto_completo)

saida = r"E:\Engaja-Central\transcricao_audio.txt"
with open(saida, "w", encoding="utf-8") as f:
    f.write(texto_completo)
print(f"\nSalvo em: {saida}")
