import os
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

video_path = r'E:\Engaja-Central\media\inbound\openclaw-staged-45f73b0c-c776-4691-8056-054c735db381\input-IMG_7099---8ad9f236-76f2-4c7c-8e2b-d1d33b44a05b.mp4'
output_path = r'E:\Engaja-Central\producao\Fashion Store Campinas\videos\IMG_7099_legenda_reels.mp4'
os.makedirs(os.path.dirname(output_path), exist_ok=True)

print("Carregando vídeo...")
clip = VideoFileClip(video_path)

# Usando fonte padrão do sistema sem nome restrito do Pillow
txt_clip = (TextClip(text="ESTILO REELS\nENGAJAMENTO MÁXIMA",
                     font_size=40,
                     color="white",
                     bg_color="black",
                     size=(clip.w - 40, 150),
                     method="caption")
            .with_duration(clip.duration)
            .with_position(("center", clip.h - 220)))

print("Compondo vídeo com legenda...")
final = CompositeVideoClip([clip, txt_clip])

print("Renderizando vídeo final...")
final.write_videofile(output_path, fps=clip.fps, codec="libx264", audio_codec="aac")
print("Renderização concluída com sucesso em:", output_path)
