import re

with open('youtube_you.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Buscar todos os links no arquivo
links = re.findall(r'href="([^"]+)"', content)
playlist_links = [l for l in links if 'list=' in l]
print(f"Total de links com list= em /feed/you: {len(playlist_links)}")
for l in set(playlist_links):
    print("https://www.youtube.com" + l if l.startswith('/') else l)
