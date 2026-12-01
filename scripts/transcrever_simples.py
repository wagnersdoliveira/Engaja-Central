import whisper
model = whisper.load_model('base')
res = model.transcribe(r'E:\Engaja-Central\media\inbound\openclaw-staged-45f73b0c-c776-4691-8056-054c735db381\input-IMG_7099---8ad9f236-76f2-4c7c-8e2b-d1d33b44a05b.mp4')
print('TEXTO_ENCONTRADO:', res.get('text', ''))
for i, s in enumerate(res.get('segments', [])):
    print(f"Seg {i}: {s['start']:.1f}s - {s['end']:.1f}s: {s['text']}")
