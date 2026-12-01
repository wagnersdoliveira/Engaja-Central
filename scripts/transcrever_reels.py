import whisper

model = whisper.load_model('base')
video_path = r'E:\Engaja-Central\media\inbound\openclaw-staged-45f73b0c-c776-4691-8056-054c735db381\input-IMG_7099---8ad9f236-76f2-4c7c-8e2b-d1d33b44a05b.mp4'
res = model.transcribe(video_path, word_timestamps=True)

print('=== TRANSCRIÇÃO COM TIMESTAMPS ===')
for seg in res.get('segments', []):
    print(f"{seg['start']:.2f} -> {seg['end']:.2f}: {seg['text']}")
    if 'words' in seg:
        for w in seg['words']:
            print(f"  [{w['start']:.2f} - {w['end']:.2f}] {w['word']}")
